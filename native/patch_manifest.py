# Aggiunge al manifest Android: fotocamera, posizione, apertura da widget (carrds://) e il widget stesso
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
perm = '<uses-permission android:name="android.permission.CAMERA" />\n    <uses-feature android:name="android.hardware.camera" android:required="false" />\n'
if 'permission.CAMERA' not in s:
    s = s.replace('<application', perm + '    <application', 1)
# posizione solo mentre l'app è aperta: serve per suggerire la tessera del negozio in cui ci si trova
geo = ('<uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />\n'
       '    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />\n'
       '    <uses-feature android:name="android.hardware.location.gps" android:required="false" />\n')
if 'ACCESS_FINE_LOCATION' not in s:
    s = s.replace('<application', geo + '    <application', 1)
link = ('<intent-filter>\n'
        '                <action android:name="android.intent.action.VIEW" />\n'
        '                <category android:name="android.intent.category.DEFAULT" />\n'
        '                <category android:name="android.intent.category.BROWSABLE" />\n'
        '                <data android:scheme="carrds" />\n'
        '            </intent-filter>\n        ')
s = s.replace('</activity>', link + '</activity>', 1)
rec = ('<receiver android:name=".CarrdsWidget" android:exported="false">\n'
       '            <intent-filter><action android:name="android.appwidget.action.APPWIDGET_UPDATE" /></intent-filter>\n'
       '            <meta-data android:name="android.appwidget.provider" android:resource="@xml/carrds_widget_info" />\n'
       '        </receiver>\n    ')
s = s.replace('</application>', rec + '</application>', 1)
open(p, 'w', encoding='utf-8').write(s)
print('manifest ok')
