#!/usr/bin/env python3
"""Патчит сгенерированный Capacitor-проект: ландшафт, полный экран, вибрация, экран не гаснет."""
import re, pathlib, sys
root = pathlib.Path('android/app/src/main')
man = root / 'AndroidManifest.xml'
s = man.read_text(encoding='utf-8')
if 'sensorLandscape' not in s:
    s = s.replace('<activity', '<activity\n            android:screenOrientation="sensorLandscape"', 1)
if 'android.permission.VIBRATE' not in s:
    s = s.replace('</manifest>', '    <uses-permission android:name="android.permission.VIBRATE" />\n</manifest>')
man.write_text(s, encoding='utf-8')

java = next(root.glob('java/**/MainActivity.java'))
pkg = re.search(r'package ([\w.]+);', java.read_text()).group(1)
java.write_text(f'''package {pkg};

import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
    @Override
    public void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        goImmersive();
    }}

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {{
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) goImmersive();
    }}

    private void goImmersive() {{
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat c = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        c.hide(WindowInsetsCompat.Type.systemBars());
        c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
    }}
}}
''', encoding='utf-8')
print('Android project patched:', pkg)
