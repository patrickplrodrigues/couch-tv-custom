with open('build/apktool_decompiled/smali/app/couchtv/launcher/MainActivity.smali', 'r', encoding='utf-8') as f:
    smali = f.read()

target = '''    :cond_0
    const-string p1, "window.tv && tv.home()"

    invoke-virtual {p0, p1}, Lapp/couchtv/launcher/MainActivity;->n(Ljava/lang/String;)V

    return-void'''

replacement = '''    :cond_0
    const-string v0, "apps"

    invoke-virtual {p1, v0}, Landroid/content/Intent;->hasExtra(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_home

    const-string p1, "window.tv && tv.openApps()"

    invoke-virtual {p0, p1}, Lapp/couchtv/launcher/MainActivity;->n(Ljava/lang/String;)V

    return-void

    :cond_home
    const-string p1, "window.tv && tv.home()"

    invoke-virtual {p0, p1}, Lapp/couchtv/launcher/MainActivity;->n(Ljava/lang/String;)V

    return-void'''

assert target in smali, "Target not found in MainActivity.smali"
smali = smali.replace(target, replacement, 1)

with open('build/apktool_decompiled/smali/app/couchtv/launcher/MainActivity.smali', 'w', encoding='utf-8', newline='') as f:
    f.write(smali)
print("MainActivity.smali patched successfully!")

# Now patch AndroidManifest.xml
with open('build/apktool_decompiled/AndroidManifest.xml', 'r', encoding='utf-8') as f:
    manifest = f.read()

act_target = '</activity>\n    </application>'
if act_target not in manifest:
    act_target = '</activity>\r\n    </application>'

act_replacement = '''</activity>
        <activity android:exported="true" android:name="app.couchtv.launcher.AppsActivity" android:theme="@style/Home">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
                <category android:name="android.intent.category.LEANBACK_LAUNCHER"/>
            </intent-filter>
            <intent-filter>
                <action android:name="android.intent.action.ALL_APPS"/>
                <category android:name="android.intent.category.DEFAULT"/>
            </intent-filter>
        </activity>
    </application>'''

manifest = manifest.replace(act_target, act_replacement, 1)

with open('build/apktool_decompiled/AndroidManifest.xml', 'w', encoding='utf-8', newline='') as f:
    f.write(manifest)
print("AndroidManifest.xml patched successfully!")
