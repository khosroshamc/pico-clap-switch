from machine import Pin
import utime

# تنظیمات پایه‌ها
sound_sensor_pin = Pin(16, Pin.IN)  # پین خروجی دیجیتال سنسور KY-037
led_pin = Pin(15, Pin.OUT)          # پین خروجی برای لامپ/LED

led_state = False
last_sound_state = 0

# حداقل فاصله‌ی زمانی (میلی‌ثانیه) بین دو رویداد صدا معتبر - جلوگیری از
# چند بار شمرده‌شدن یه کف‌زدن واحد (Debounce)
DEBOUNCE_MS = 300
last_trigger_time = 0

try:
    while True:
        sound_level = sound_sensor_pin.value()
        now = utime.ticks_ms()

        # نکته‌ی اصلاح‌شده: در نسخه‌ی اصلی، تا وقتی sound_level == 1 بود
        # (یعنی کل مدتی که سنسور صدا رو تشخیص می‌داد)، شرط برقرار می‌موند.
        # چون حلقه بدون تأخیر با سرعت بسیار بالا اجرا می‌شد، یه کف‌زدن واحد
        # می‌تونست چندین بار پشت سر هم لامپ رو روشن/خاموش کنه (لرزش).
        # این نسخه فقط به "لبه‌ی صعودی" سیگنال (از ۰ به ۱) واکنش نشون می‌ده
        # و بین دو رویداد حداقل DEBOUNCE_MS فاصله می‌ذاره.
        if sound_level == 1 and last_sound_state == 0:
            if utime.ticks_diff(now, last_trigger_time) > DEBOUNCE_MS:
                led_state = not led_state
                led_pin.value(1 if led_state else 0)
                print("لامپ روشن شد" if led_state else "لامپ خاموش شد")
                last_trigger_time = now

        last_sound_state = sound_level
        utime.sleep_ms(10)

except KeyboardInterrupt:
    pass
