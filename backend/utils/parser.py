

import zipfile
import plistlib
import json
import os
from pyaxmlparser import APK

def parse_apk(file_path,icon_save_path):
    """
    Placeholder function to parse APK file.
    Returns a dict: {app_name, bundle_id, version, platform}
    """
    apkf = APK(file_path)
    info = {
        "app_name": apkf.application,
        "bundle_id": apkf.package,
        "version": apkf.version_name,
        "platform": "android",
    }
    icon_path = None
    try:
        icon_name = apkf.get_app_icon()
        if icon_name and icon_save_path:
            icon_data = apkf.get_file(icon_name)
            if icon_data:
                with open(icon_save_path, "wb") as f:
                    f.write(icon_data)
                icon_path = icon_save_path
    except Exception as e:
        # 获取不到 icon 就算了
        pass
    info["icon_path"] = icon_path
    return info
    # Since parsing AndroidManifest.xml is complex, use placeholder values.
    # In real implementation, would parse the manifest.
    base = os.path.basename(file_path)
    return {
        "app_name": base.rsplit('.', 1)[0],
        "bundle_id": "com.example.placeholder",
        "version": "1.0.0",
        "platform": "android"
    }

def parse_ipa(file_path):
    """
    Parse IPA file (ZIP) and extract Info.plist for app info.
    Returns a dict: {app_name, bundle_id, version, platform}
    """
    with zipfile.ZipFile(file_path, 'r') as ipa:
        # Find the path to Info.plist inside Payload/*.app/Info.plist
        info_plist_path = None
        for name in ipa.namelist():
            if name.endswith('Info.plist') and name.startswith('Payload/'):
                info_plist_path = name
                break
        if info_plist_path is None:
            raise ValueError("Info.plist not found in IPA")
        with ipa.open(info_plist_path) as plist_file:
            plist_data = plistlib.load(plist_file)
            app_name = plist_data.get('CFBundleDisplayName') or plist_data.get('CFBundleName') or "Unknown"
            bundle_id = plist_data.get('CFBundleIdentifier', "Unknown")
            version = plist_data.get('CFBundleShortVersionString', "Unknown")
            return {
                "app_name": app_name,
                "bundle_id": bundle_id,
                "version": version,
                "platform": "ios"
            }

def parse_hap(file_path):
    """
    Parse HAP file (ZIP) and extract manifest.json for app info.
    Returns a dict: {app_name, bundle_id, version, platform}
    """
    with zipfile.ZipFile(file_path, 'r') as hap:
        manifest_path = None
        for name in hap.namelist():
            if name.endswith('manifest.json'):
                manifest_path = name
                break
        if manifest_path is None:
            raise ValueError("manifest.json not found in HAP")
        with hap.open(manifest_path) as manifest_file:
            manifest_data = json.load(manifest_file)
            app_name = manifest_data.get('app', {}).get('name', "Unknown")
            bundle_id = manifest_data.get('app', {}).get('bundleName', "Unknown")
            version = manifest_data.get('app', {}).get('version', "Unknown")
            return {
                "app_name": app_name,
                "bundle_id": bundle_id,
                "version": version,
                "platform": "harmony"
            }