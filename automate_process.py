import os
import requests
import json
import itertools
import logging
from datetime import datetime

# ==========================
# 🔧 GLOBAL CONFIGURATION
# ==========================

API_KEY_NAME = "X-API-Key"
API_KEY = os.getenv("WORKER_API_KEY", "test")

SERVERS = [
    # "http://45.194.46.182:8503/process",
    # "http://3.110.44.232:8501/process"
    "http://203.190.154.12:8501/process"
]

API_URL = "https://gurugram.roadathena.com"


# ==========================
# 🔧 MODEL CONFIG DEFINITIONS
# ==========================

from pprint import pprint

# --- Existing AF CONF ---
AF_CONF_INFO = {
    "Pothole": 45,
    "Crack/L-H": 50,
    "Webcrack": 45,
    "Patch": 79,
    "Garbage": 45,
    "Manhole": 45,
    "Waterlog": 45
}

AF_MODEL = {
    "name": "Pavement Model",
    "model_path": "pavement/modelData/AF_30052024_merged.pt",
    "selected_classes": [
        "Pothole", "Crack/L-H", "Webcrack",
        "Patch", "Garbage", "Manhole"
    ],
    "conf_info": AF_CONF_INFO
}

# ===== UPDATED ANKUR MODEL =====
# Direct conf_info mapping — NO functions used
ANKUR_CONF_INFO = {
    "ALLIGATOR_CRACK": 45,
    "CHEVRON_MARKING": 45,
    "CORNER_CRACK": 45,
    "DUST": 45,
    "EDGE_CRACK": 45,
    "EDGE_DROP": 45,
    "ENCROACHMENT": 45,
    "GARBAGE": 45,
    "MAJOR_LONGITUDINAL_CRACK": 45,
    "MANHOLE": 45,
    "MINOR_LONGITUDINAL_CRACK": 45,
    "PATCH": 45,
    "PAVERBLOCK": 45,
    "POTHOLE": 45,
    "RAVELLING": 45,
    "RUTTING": 45,
    "TRANSVERSE_CRACK": 45,
    "WATER_LOGGING": 45,
    "WATER_STAGNATION": 45
}

ANKUR_MODEL = {
    "name": "Pavement Model",
    "model_path": "pavement/modelData/3Oct_best.pt",
    "selected_classes": [
        "ALLIGATOR_CRACK", "CHEVRON_MARKING", "CORNER_CRACK",
        "DUST", "EDGE_CRACK", "EDGE_DROP", "ENCROACHMENT",
        "GARBAGE", "MAJOR_LONGITUDINAL_CRACK", "MANHOLE",
        "MINOR_LONGITUDINAL_CRACK", "PATCH", "PAVERBLOCK",
        "POTHOLE", "RAVELLING", "RUTTING", "TRANSVERSE_CRACK",
        "WATER_LOGGING", "WATER_STAGNATION"
    ],
    "conf_info": ANKUR_CONF_INFO
}


# ==========================
# TIME SETTINGS (only one TRUE)
# ==========================

def set_time_mode(mode):
    return {
        "add_time": mode == "add",
        "subtract_time": mode == "subtract",
        "same_time": mode == "same",
        "upload_to_s3": True,
        "blur_background": False,
        "download_video_files": True,
        "process_videos": True,
        "clear_storage": False,
        "Add_ndd_headers": True
    }


# Tracking settings
TRACKING_INFO = {
    "maxDisappeared": 10,
    "maxDistance": 150,
    "dot": 20
}


# ==========================
# LOGGING
# ==========================

LOG_FILE = "process_log.txt"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_road_event(road_id, survey_id, model, server, status, time_mode):
    logging.info(
        f"\nROAD LOG:\n"
        f"    RoadID: {road_id}\n"
        f"    SurveyID: {survey_id}\n"
        f"    Model: {model['name']}\n"
        f"    ModelPath: {model['model_path']}\n"
        f"    TimeSetting: {time_mode}\n"
        f"    Server: {server}\n"
        f"    Status: {status}\n"
    )


# ==========================
# PAYLOAD BUILDER
# ==========================

def build_payload(survey_id, road_id, model, extra_settings):
    return {
        "surveyId": str(survey_id),
        "roadId": str(road_id),
        "api_url": API_URL,
        "selected_model": model["name"],
        "model_path": model["model_path"],
        "selected_classes": model["selected_classes"],
        "sensitivity": 45,
        "model_settings": {
            "conf_info": model["conf_info"],
            "tracking_info": TRACKING_INFO
        },
        "extra_settings": extra_settings
    }


# ==========================
# ROUND-ROBIN SERVER PROCESSING
# ==========================

def process_roads(survey_id, road_ids, model, time_mode):
    extra_settings = set_time_mode(time_mode)
    headers = {API_KEY_NAME: API_KEY, "Content-Type": "application/json"}
    server_cycle = itertools.cycle(SERVERS)

    for road_id in road_ids:
        payload = build_payload(survey_id, road_id, model, extra_settings)
        server = next(server_cycle)

        try:
            response = requests.post(server, headers=headers, data=json.dumps(payload), timeout=60)

            if response.status_code == 200:
                print(f"[SUCCESS] Road {road_id} processed on {server}")
                log_road_event(road_id, survey_id, model, server, "SUCCESS", time_mode)

            else:
                print(f"[FAIL] Road {road_id} failed on {server}, retrying...")
                retry_server = next(server_cycle)

                retry_response = requests.post(retry_server, headers=headers, data=json.dumps(payload), timeout=60)

                if retry_response.status_code == 200:
                    print(f"[RETRY SUCCESS] Road {road_id} -> {retry_server}")
                    log_road_event(road_id, survey_id, model, retry_server, "RETRY SUCCESS", time_mode)
                else:
                    print(f"[RETRY FAIL] Road {road_id} also failed.")
                    log_road_event(road_id, survey_id, model, retry_server, "RETRY FAIL", time_mode)

        except Exception as e:
            print(f"[ERROR] Exception for Road {road_id}: {e}")
            log_road_event(road_id, survey_id, model, server, f"EXCEPTION: {e}", time_mode)


# ==========================
# ENTRY POINT MENU
# ==========================

if __name__ == "__main__":

    print("\n================ MODEL SELECTION ================\n")
    print("1️⃣  AF Model")
    print("2️⃣  Ankur Model")
    print("================================================\n")
    choice = input("Select model (1 or 2): ").strip()

    if choice == "1":
        model = AF_MODEL
    elif choice == "2":
        model = ANKUR_MODEL
    else:
        print("❌ Invalid option.")
        exit()

    print("\n======== TIME MODE ========\n")
    print("1️⃣  add_time")
    print("2️⃣  subtract_time")
    print("3️⃣  same_time")
    print("===========================\n")

    t_choice = input("Select time mode (1,2,3): ").strip()
    time_mode_map = {"1": "add", "2": "subtract", "3": "same"}

    if t_choice not in time_mode_map:
        print("❌ Invalid time mode.")
        exit()

    time_mode = time_mode_map[t_choice]

    survey_id = 35
    road_ids = list(range(1119,1120))

    print(f"\nProcessing {len(road_ids)} roads...\n")
    process_roads(survey_id, road_ids, model, time_mode)

    print("\nProcessing completed. Log saved to process_log.txt")
