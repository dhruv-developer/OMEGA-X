from androguard.misc import AnalyzeAPK
from androguard.core import apk
from typing import List, Dict
import re


class StaticAnalyzer:
    def __init__(self):
        self.dangerous_permissions = [
            "android.permission.READ_SMS",
            "android.permission.SEND_SMS",
            "android.permission.RECEIVE_SMS",
            "android.permission.READ_CONTACTS",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.ACCESS_COARSE_LOCATION",
            "android.permission.RECORD_AUDIO",
            "android.permission.CAMERA",
            "android.permission.READ_CALL_LOG",
            "android.permission.WRITE_CALL_LOG",
            "android.permission.SYSTEM_ALERT_WINDOW",
            "android.permission.BIND_ACCESSIBILITY_SERVICE"
        ]
        
        self.dangerous_apis = [
            "Landroid/telephony/SmsManager",
            "Landroid/telephony/TelephonyManager",
            "Landroid/location/LocationManager",
            "Landroid/hardware/Camera",
            "Landroid/media/AudioRecord",
            "Landroid/content/ClipboardManager",
            "Landroid/view/accessibility/AccessibilityService"
        ]

    async def analyze(self, apk_path: str) -> Dict:
        try:
            a, d, dx = AnalyzeAPK(apk_path)
            
            result = {
                "permissions": self._extract_permissions(a),
                "activities": self._extract_activities(a),
                "services": self._extract_services(a),
                "receivers": self._extract_receivers(a),
                "urls": self._extract_urls(d),
                "ips": self._extract_ips(d),
                "domains": self._extract_domains(d),
                "certificates": self._extract_certificates(a),
                "reflection_usage": self._check_reflection(d),
                "dynamic_loading": self._check_dynamic_loading(d),
                "native_libraries": self._extract_native_libraries(a),
                "dangerous_apis": self._extract_dangerous_apis(d),
                "accessibility_usage": self._check_accessibility(a),
                "sms_apis": self._extract_sms_apis(d),
                "clipboard_apis": self._extract_clipboard_apis(d),
                "screen_capture_apis": self._extract_screen_capture_apis(d),
                "risk_flags": self._generate_risk_flags(a, d)
            }
            
            return result
            
        except Exception as e:
            print(f"Static analysis error: {e}")
            return {}

    def _extract_permissions(self, a: apk.APK) -> List[str]:
        return a.get_permissions()

    def _extract_activities(self, a: apk.APK) -> List[str]:
        return a.get_activities()

    def _extract_services(self, a: apk.APK) -> List[str]:
        return a.get_services()

    def _extract_receivers(self, a: apk.APK) -> List[str]:
        return a.get_receivers()

    def _extract_urls(self, d) -> List[str]:
        urls = []
        for string in d.get_strings():
            if re.match(r'^https?://', string):
                urls.append(string)
        return urls

    def _extract_ips(self, d) -> List[str]:
        ips = []
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        for string in d.get_strings():
            if re.match(ip_pattern, string):
                ips.append(string)
        return ips

    def _extract_domains(self, d) -> List[str]:
        domains = []
        domain_pattern = r'[a-zA-Z0-9][a-zA-Z0-9-]{1,61}[a-zA-Z0-9]\.[a-zA-Z]{2,}'
        for string in d.get_strings():
            if re.match(domain_pattern, string):
                domains.append(string)
        return domains

    def _extract_certificates(self, a: apk.APK) -> List[Dict]:
        certs = a.get_certificates()
        return [{"issuer": cert.issuer, "subject": cert.subject} for cert in certs]

    def _check_reflection(self, d) -> bool:
        reflection_methods = ["Ljava/lang/reflect/Method", "Ljava/lang/Class"]
        for method in reflection_methods:
            if method in str(d.get_classes()):
                return True
        return False

    def _check_dynamic_loading(self, d) -> bool:
        dynamic_loading = ["DexClassLoader", "PathClassLoader"]
        for loader in dynamic_loading:
            if loader in str(d.get_classes()):
                return True
        return False

    def _extract_native_libraries(self, a: apk.APK) -> List[str]:
        return a.get_libraries()

    def _extract_dangerous_apis(self, d) -> List[str]:
        dangerous = []
        for api in self.dangerous_apis:
            if api in str(d.get_classes()):
                dangerous.append(api)
        return dangerous

    def _check_accessibility(self, a: apk.APK) -> bool:
        manifest = a.get_android_manifest_axml()
        xml_str = manifest.get_xml()
        return "accessibility" in xml_str.lower()

    def _extract_sms_apis(self, d) -> List[str]:
        sms_apis = ["sendTextMessage", "sendMultipartTextMessage"]
        found = []
        for api in sms_apis:
            if api in str(d.get_methods()):
                found.append(api)
        return found

    def _extract_clipboard_apis(self, d) -> List[str]:
        clipboard_apis = ["getText", "setText", "getPrimaryClip"]
        found = []
        for api in clipboard_apis:
            if api in str(d.get_methods()):
                found.append(api)
        return found

    def _extract_screen_capture_apis(self, d) -> List[str]:
        screen_apis = ["takeScreenshot", "screenshot"]
        found = []
        for api in screen_apis:
            if api in str(d.get_methods()):
                found.append(api)
        return found

    def _generate_risk_flags(self, a: apk.APK, d) -> List[str]:
        flags = []
        
        # Check for dangerous permissions
        permissions = a.get_permissions()
        for perm in self.dangerous_permissions:
            if perm in permissions:
                flags.append(f"DANGEROUS_PERMISSION: {perm}")
        
        # Check for obfuscation
        if self._check_reflection(d):
            flags.append("REFLECTION_USAGE")
        
        if self._check_dynamic_loading(d):
            flags.append("DYNAMIC_LOADING")
        
        # Check for native code
        if a.get_libraries():
            flags.append("NATIVE_CODE")
        
        return flags


static_analyzer = StaticAnalyzer()
