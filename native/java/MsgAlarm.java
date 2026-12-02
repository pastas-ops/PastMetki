package com.pastmetki.app;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.os.Build;

// Частая проверка сообщений (1-10 мин) без постоянного уведомления: будильник срабатывает, проверяет и ставит следующий.
// Если система остановит цепочку (перезагрузка, принудительная остановка), её восстановит MsgJobService (раз в ~15 мин) или запуск приложения.
public class MsgAlarm extends BroadcastReceiver {
    static final int REQ = 7002;

    static PendingIntent pi(Context c) {
        Intent i = new Intent(c, MsgAlarm.class);
        i.setAction("com.pastmetki.app.MSG_CHECK");
        int f = PendingIntent.FLAG_UPDATE_CURRENT;
        if (Build.VERSION.SDK_INT >= 23) f |= PendingIntent.FLAG_IMMUTABLE;
        return PendingIntent.getBroadcast(c, REQ, i, f);
    }

    static void cancel(Context c) {
        try {
            AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
            if (am != null) am.cancel(pi(c));
        } catch (Throwable t) { }
    }

    static void schedule(Context c) {
        try {
            int m = PmData.sp(c).getInt("sy_min", 0);
            boolean on = PmData.sp(c).getBoolean("sy_on", true);
            String uid = PmData.sp(c).getString("sy_uid", "");
            if (m <= 0 || !on || uid == null || uid.length() == 0) { cancel(c); return; }
            AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
            if (am == null) return;
            long at = System.currentTimeMillis() + m * 60000L;
            PendingIntent p = pi(c);
            if (Build.VERSION.SDK_INT >= 31 && !am.canScheduleExactAlarms()) {
                am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p);
            } else if (Build.VERSION.SDK_INT >= 23) {
                am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p);
            } else {
                am.set(AlarmManager.RTC_WAKEUP, at, p);
            }
        } catch (Throwable t) { }
    }

    @Override
    public void onReceive(final Context ctx, Intent intent) {
        final Context c = ctx.getApplicationContext();
        schedule(c);
        final PendingResult pr = goAsync();
        new Thread(new Runnable() {
            @Override public void run() {
                try { MsgSync.run(c); } catch (Throwable t) { }
                try { pr.finish(); } catch (Throwable t) { }
            }
        }).start();
    }
}
