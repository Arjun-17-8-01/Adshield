


# import subprocess
# import re
# import google.generativeai as genai


# genai.configure(api_key="AIzaSyDcVehYuHAo43cGDIDY_t8S_xoyiU_Yaug")


# def extract_features(apk_path):
#     """
#     Static APK feature extraction
#     Safe on any OS (even if aapt/strings missing)
#     """

#     features = {
#         "internet_permission": 0,
#         "overlay_permission": 0,
#         "boot_permission": 0,
#         "ad_sdk_present": 0,
#         "suspicious_receiver": 0
#     }

 
#     try:
#         output = subprocess.check_output(
#             ["aapt", "dump", "permissions", apk_path],
#             stderr=subprocess.DEVNULL,
#             universal_newlines=True
#         )

#         if "INTERNET" in output:
#             features["internet_permission"] = 1
#         if "SYSTEM_ALERT_WINDOW" in output:
#             features["overlay_permission"] = 1
#         if "RECEIVE_BOOT_COMPLETED" in output:
#             features["boot_permission"] = 1

#     except Exception:
#         pass

   
#     try:
#         strings = subprocess.check_output(
#             ["strings", apk_path],
#             stderr=subprocess.DEVNULL,
#             universal_newlines=True
#         )

#         ad_sdks = [
#             "admob",
#             "facebook.ads",
#             "unityads",
#             "startapp",
#             "applovin",
#             "chartboost"
#         ]

#         s = strings.lower()

#         for sdk in ad_sdks:
#             if sdk in s:
#                 features["ad_sdk_present"] = 1

#         if re.search(r"boot_completed|system_alert", s):
#             features["suspicious_receiver"] = 1

#     except Exception:
#         pass

#     return features


# def gemini_analysis(features):
#     """
#     Gemini explanation (safe)
#     """

#     try:
#         model = genai.GenerativeModel("gemini-2.5-flash")

#         prompt = f"""
# You are a mobile security analyzer.

# Analyze Android APK advertisement behavior based on features.

# Features:
# {features}

# Decide:
# - Is ad manipulation likely?
# - Risk Level: Low / Medium / High
# - Reasoning
# """

#         response = model.generate_content(prompt)
#         return response.text

#     except Exception as e:
#         return f"Gemini analysis failed: {str(e)}"



from loguru import logger
logger.remove()  # 🚀 STOP ALL ANDROGUARD DEBUG LOGS

from androguard.misc import AnalyzeAPK
import google.generativeai as genai


# ---------------- GEMINI CONFIG ----------------
genai.configure(api_key="AIzaSyDcVehYuHAo43cGDIDY_t8S_xoyiU_Yaug")


def extract_features(apk_path):

    features = {
        "internet_permission": 0,
        "overlay_permission": 0,
        "boot_permission": 0,
        "ad_sdk_present": 0,
        "suspicious_receiver": 0
    }

    try:
        a, d, dx = AnalyzeAPK(apk_path)

        permissions = a.get_permissions()

        if "android.permission.INTERNET" in permissions:
            features["internet_permission"] = 1

        if "android.permission.SYSTEM_ALERT_WINDOW" in permissions:
            features["overlay_permission"] = 1

        if "android.permission.RECEIVE_BOOT_COMPLETED" in permissions:
            features["boot_permission"] = 1

        # Ad SDK Detection
        class_names = [c.get_name().lower() for c in d.get_classes()]
        ad_sdks = [
            "admob", "facebook", "unityads",
            "startapp", "applovin",
            "chartboost", "ironsource"
        ]

        for cname in class_names:
            if any(sdk in cname for sdk in ad_sdks):
                features["ad_sdk_present"] = 1
                break

        # Receiver check
        receivers = a.get_receivers()
        for r in receivers:
            if "boot" in r.lower():
                features["suspicious_receiver"] = 1
                break

    except Exception as e:
        print("Feature extraction error:", e)

    return features


def gemini_analysis(features):

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")

        suspicious_count = sum(features.values())

        prompt = f"""
You are a strict Android malware detection expert.

If suspicious indicators >= 3 → HIGH RISK.
If suspicious indicators == 2 → MEDIUM RISK.
If suspicious indicators <= 1 → LOW RISK.

Suspicious indicator count: {suspicious_count}

Features:
{features}

Respond EXACTLY in this format:

Risk Level:
Reason:
Security Recommendation:
"""

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"Gemini analysis failed: {str(e)}"