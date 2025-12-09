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

# Servers to send requests (Make sure commas are in place!)
SERVERS = [

    ## server 1 
    "http://45.194.46.182:8501/process",
    ## server 2 
    # "http://203.190.154.12:8501/process",
    # "http://localhost:8501/process"
    # "http://3.110.44.232:8501/process"
    
]

# ---- User Editable Settings ----
## Enter the api you want to do processing 
API_URL = "https://mcbhubneshwar.roadathena.com"
## Select the model 
SELECTED_MODEL = "Roadathena Model"
## select the pavement model you want to use 
MODEL_PATH = "pavement/modelData/3Oct_best.pt"




if SELECTED_MODEL == "Roadathena Model":

    ## pavement model classes
    SELECTED_CLASSES = [
        "14_01_STOP",
        "14_02_GIVE_WAY",
        "14_05_BULLOCK_AND_HAND_CARTS_PROHIBITED",
        "14_12_TRUCKS_PROHIBITED",
        "14_14_CONSTRUCTION_VEHICLE_PROHIBITED",
        "14_16_TWO_WHEELER_PROHIBITED",
        "14_18_PEDESTRIAN_PROHIBITED",
        "14_19_HORN_PROHIBITED",
        "14_20_NO_ENTRY",
        "14_21_ONE_WAY",
        "14_22_LEFT_TURN_PROHIBITED",
        "14_23_RIGHT_TURN_PROHIBITED",
        "14_24_OVERTAKING_PROHIBITED",
        "14_25_U_TURN_PROHIBITED",
        "14_28_PRIORITY_TO_VEHICLES_FROM_OPPOSITE_DIRECTION",
        "14_29_NO_STANDING",
        "14_30_NO_STOPPING",
        "14_31_NO_PARKING",
        "14_35_HEIGHT_LIMIT",
        "14_39_MAXIMUM_SPEED_LIMIT",
        "14_40A_MAXIMUM_SPEED_LIMIT_VEHICLE_TYPE",
        "14_42_RESTRICTION_END_SIGN",
        "14_43_COMPULSORY_AHEAD",
        "14_44_COMPULSORY_AHEAD_OR_RIGHT_TURN",
        "14_47_COMPULSORY_TURN_LEFT",
        "14_49_COMPULSORY_TURN_LEFT_IN_ADVANCE_OF_JUNCTION",
        "14_50_COMPULSORY_KEEP_LEFT",
        "14_51_COMPULSORY_KEEP_RIGHT",
        "14_52_PASS_EITHER_SIDE",
        "14_58_BUS_WAY_BUSES_ONLY",
        "14_59_COMPULSORY_SOUND_HORN",
        "15_01_LEFT_HAND_CURVE",
        "15_02_RIGHT_HAND_CURVE",
        "15_03_RIGHT_HAIRPIN_BEND",
        "15_04_LEFT_HAIRPIN_BEND",
        "15_05_RIGHT_REVERSE_BEND",
        "15_06_LEFT_REVERSE_BEND",
        "15_07_SERIES_OF_BENDS",
        "15_09_SIDE_ROAD_RIGHT",
        "15_10_SIDE_ROAD_LEFT",
        "15_11_Y_INTERSECTION",
        "15_12_Y_INTERSECTION",
        "15_13_Y_INTERSECTION",
        "15_14_CROSS_ROADS",
        "15_15_ROUNDABOUT",
        "15_16_TRAFFIC_SIGNALS",
        "15_17_T_INTERSECTION",
        "15_18_T_INTERSECTION_MAJOR_ROAD_AHEAD",
        "15_19_MAJOR_ROAD_AHEAD",
        "15_20_STAGGERED_INTERSECTION",
        "15_21_MERGING_TRAFFIC",
        "15_22A_MERGING_TRAFFIC_AHEAD_FROM_RIGHT",
        "15_22_MERGING_TRAFFIC_AHEAD_FROM_LEFT",
        "15_23_NARROW_ROAD_AHEAD",
        "15_24_ROAD_WIDENS",
        "15_25_NARROW_BRIDGE_AHEAD",
        "15_26_STEEP_ASCENT",
        "15_27_STEEP_DESCENT",
        "15_28_REDUCED_CARRIAGEWAY_LEFT_LANE_REDUCED",
        "15_29_REDUCED_CARRIAGEWAY RIGHT LANES REDUCED",
        "15_29_REDUCED_CARRIAGEWAY_RIGHT_LANES_REDUCED",
        "15_29_REDUCED_CARRIAGEWAY_RIGHT_LANE_REDUCED",
        "15_30_START_OF_DUAL_CARRIAGEWAY",
        "15_31_END_OF_DUAL_CARRIAGEWAY",
        "15_32_GAP_IN_MEDIAN",
        "15_33_PEDESTRIAN_CROSSING",
        "15_34_SCHOOL_AHEAD",
        "15_35_BUILT_UP_AREA",
        "15_36_TWO_WAY_OPERATION",
        "15_41_TRAFFIC_DIVERSION_ON_DUAL_CARRIAGEWAY",
        "15_42_PEOPLE_AT_WORK",
        "15_43_DANGER_WARNING",
        "15_47_CYCLE_ROUTE_AHEAD",
        "15_48_DANGEROUS_DIP",
        "15_49_SPEED_BREAKER",
        "15_50_RUMBLE_STRIP",
        "15_57_OVERHEAD_CABLES",
        "15_60_BARRIER",
        "15_65_FALLING_ROCKS",
        "15_66_CATTLE_CROSSING",
        "15_67_WILD_ANIMALS",
        "15_71_GUARDED_RAILWAY_CROSSING",
        "15_72_CRASH_PRONE_AREA_AHEAD",
        "15_73_U_TURN_AHEAD",
        "15_74_SINGLE_CHEVRON",
        "15_76_DOUBLE_CHEVRON",
        "15_77_TRIPLE_CHEVRON",
        "15_78_OBJECT_HAZARD_LEFT",
        "15_79_OBJECT_HAZARD_RIGHT",
        "15_80_TWO_WAY_OBJECT_HAZARD_MARKER",
        "16_01A_INCLUSION_OF_CAUTIONARY_AND_REGULATORY_SIGNS_IN_ADVANCE_DIRECTION_SIGNS",
        "16_01_STACK_TYPE_ADVANCE_DIRECTION_SIGN",
        "16_02_MAP_TYPE_ADVANCE_DIRECTION_SIGN",
        "16_03_MAP_ADVANCE_DIRECTION_SIGN_ON_ROUNDABOUT",
        "16_04_FLAG_TYPE_DIRECTION_SIGN",
        "16_05_REASSURANCE_SIGN",
        "16_06_PLACE_IDENTIFICATION_SIGN",
        "16_07_TRUCK_LAY_BY_SIGN",
        "16_08_TOLL_BOOTH_AHEAD_SIGN",
        "16_10_GANTRY_MOUNTED_ADVANCE_DIRECTION_SIGN_AHEAD_OF_A_GRADE_SEPARATED_JUNCTION",
        "16_11_GANTRY_MOUNTED_ADVANCE_DIRECTION_AHEAD_OF_A_AT_GRADE_JUNCTION",
        "16_12_ADVANCE_DIRECTION_SIGNS_FOR_AN_INTERCHANGE",
        "16_15_EXPRESSWAY_AHEAD_SIGN",
        "16_16_GANTRY_MOUNTED_ADVANCE_DIRECTION_SIGN_AHEAD_OF_FLYOVER_IN_URBAN_CITY_ROADS",
        "17_01_EATING_PLACE",
        "17_03_RESTING_PLACE",
        "17_05_TOILET",
        "17_06_FILLING_STATION",
        "17_07_HOSPITAL",
        "17_08_EMERGENCY_SOS_FACILITY",
        "17_09_U_TURN_AHEAD",
        "17_13_POLICE_STATION",
        "17_32_EXIT_RAMP_FOR_EXPRESSWAY",
        "17_33_EXPRESSWAY_SYMBOL",
        "17_35_BUS_STOP",
        "17_43_EMERGENCY_HELPLINE_NUMBER",
        "17_46_REST_AND_SERVICE_AREA_SIGN",
        "20_04_VEHICLE_CATEGORY_AND_SPEED_WISE_LANE_DEDICATION_INFORMATION_SIGNS",
        "22_01_STATE_HIGHWAY_ROUTE_MARK_SIGN",
        "22_02_NATIONAL_HIGHWAY_ROUTE_MARKER_SIGN",
        "24_02_LANDMARK_IDENTIFICATION_SIGN",
        "25_01_TOLL_PLAZA_AHEAD_OVERHEAD_CANTILEVER_SIGN",
        "25_02_TOLL_LANE_INFORMATION_OVERHEAD_SIGN",
        "25_03_TOLL_PLAZA_CANOPY_SIGN",
        "ALLIGATOR_CRACK",
        "ARROW_MARKING",
        "BLEEDING",
        "BLOCKED_DRAINAGE",
        "BLOCKED_KERB_DRAINAGE",
        "CATTLE",
        "CCTV_CAMERA",
        "CHEVRON_MARKING",
        "CORNER_CRACK",
        "DAMAGED_ANTI_GLARE",
        "DAMAGED_ATTENUATORS",
        "DAMAGED_CONCRETE_BARRIER",
        "DAMAGED_COVER_SLABS_OVER_DRAIN",
        "DAMAGED_DELINATORS",
        "DAMAGED_FOOTPATH",
        "DAMAGED_KERB",
        "DAMAGED_MANHOLE",
        "DAMAGED_METAL_BEAM_CRASH_BARRIER",
        "DAMAGED_PAVERBLOCK",
        "DAMAGED_PEDESTRIAN_GUARD_RAIL",
        "DAMAGED_POLES",
        "DAMAGED_RUMBLE_STRIPS",
        "DAMAGED_R_O_W_PILLAR",
        "DAMAGED_SIGN",
        "DAMAGED_SOLAR_BLINKER",
        "DAMAGED_SPEED_BREAKER",
        "DIAGONAL_CRACK",
        "DIAGONAL_MARKING",
        # "DUST",
        "EDGE_CRACK",
        # "EDGE_DROP",
        "ENCROACHMENT",
        "FACILITY_MARKING",
        "FADED_ARROW_MARKING",
        "FADED_CHEVRON_MARKING",
        "FADED_CONCRETE_BARRIER",
        "FADED_DIAGONAL_MARKING",
        "FADED_EDGE_MARKING",
        "FADED_GUARD_RAIL",
        "FADED_KERB",
        "FADED_LANE_MARKING",
        "FADED_SIGN",
        "FADED_ZEBRA_CROSSING",
        "GAP_IN_MEDIAN_VEGETATION",
        "GARBAGE",
        "GUARD_POSTS",
        "KERB_VIOLATION",
        "KM_STONE",
        "LANE_MARKING",
        "MAJOR_LONGITUDINAL_CRACK",
        "MANHOLE",
        "MINOR_LONGITUDINAL_CRACK",
        "MISSING_COVER_SLABS_OVER_DRAIN",
        "MISSING_PAVERBLOCK",
        "MISSING_STUDS",
        "OBSTRUCTED_SIGN",
        "OVERFLOWING_DAMAGED_DUSTBIN",
        "PATCH",
        "PAVERBLOCK",
        "POTHOLE",
        "RAVELING",
        # "RAVELLING",
        "REFLECTION_CRACK",
        # "ROAD",
        "RUTTING",
        "R_O_W_PILLAR",
        "SLIPPAGE",
        "SOLAR_BLINKER",
        "SOS_FACILITY",
        "SPEED_DISPLAY_BOARD",
        "TRANSVERSE_CRACK",
        "UNAUTHORIZED_MEDIAN_OPENING",
        "UNAUTHORIZED_SIGN_BOARDS",
        # "UNPAVED_ROAD",
        "VEGETATED_PAVEMENT",
        "VEGETATION_GROWTH_ON_SHOULDERS",
        "VEGETATION_KERB",
        "VEGETATION_MBCB",
        "VEGETATION_OBSTRUCTION_AT_POSTS",
        # "VEGETATION_SIGN",
        "WATER_LOGGING",
        # "WATER_STAGNATION"
    ]

    ## model confidence value
    SENSITIVITY = 45

    ## classes confidence values
    CONF_INFO = {
        "14_01_STOP": 45,
        "14_02_GIVE_WAY": 45,
        "14_05_BULLOCK_AND_HAND_CARTS_PROHIBITED": 45,
        "14_12_TRUCKS_PROHIBITED": 45,
        "14_14_CONSTRUCTION_VEHICLE_PROHIBITED": 45,
        "14_16_TWO_WHEELER_PROHIBITED": 45,
        "14_18_PEDESTRIAN_PROHIBITED": 45,
        "14_19_HORN_PROHIBITED": 45,
        "14_20_NO_ENTRY": 45,
        "14_21_ONE_WAY": 45,
        "14_22_LEFT_TURN_PROHIBITED": 45,
        "14_23_RIGHT_TURN_PROHIBITED": 45,
        "14_24_OVERTAKING_PROHIBITED": 45,
        "14_25_U_TURN_PROHIBITED": 45,
        "14_28_PRIORITY_TO_VEHICLES_FROM_OPPOSITE_DIRECTION": 45,
        "14_29_NO_STANDING": 45,
        "14_30_NO_STOPPING": 45,
        "14_31_NO_PARKING": 45,
        "14_35_HEIGHT_LIMIT": 45,
        "14_39_MAXIMUM_SPEED_LIMIT": 45,
        "14_40A_MAXIMUM_SPEED_LIMIT_VEHICLE_TYPE": 45,
        "14_42_RESTRICTION_END_SIGN": 45,
        "14_43_COMPULSORY_AHEAD": 45,
        "14_44_COMPULSORY_AHEAD_OR_RIGHT_TURN": 45,
        "14_47_COMPULSORY_TURN_LEFT": 45,
        "14_49_COMPULSORY_TURN_LEFT_IN_ADVANCE_OF_JUNCTION": 45,
        "14_50_COMPULSORY_KEEP_LEFT": 45,
        "14_51_COMPULSORY_KEEP_RIGHT": 45,
        "14_52_PASS_EITHER_SIDE": 45,
        "14_58_BUS_WAY_BUSES_ONLY": 45,
        "14_59_COMPULSORY_SOUND_HORN": 45,
        "15_01_LEFT_HAND_CURVE": 45,
        "15_02_RIGHT_HAND_CURVE": 45,
        "15_03_RIGHT_HAIRPIN_BEND": 45,
        "15_04_LEFT_HAIRPIN_BEND": 45,
        "15_05_RIGHT_REVERSE_BEND": 45,
        "15_06_LEFT_REVERSE_BEND": 45,
        "15_07_SERIES_OF_BENDS": 45,
        "15_09_SIDE_ROAD_RIGHT": 45,
        "15_10_SIDE_ROAD_LEFT": 45,
        "15_11_Y_INTERSECTION": 45,
        "15_12_Y_INTERSECTION": 45,
        "15_13_Y_INTERSECTION": 45,
        "15_14_CROSS_ROADS": 45,
        "15_15_ROUNDABOUT": 45,
        "15_16_TRAFFIC_SIGNALS": 45,
        "15_17_T_INTERSECTION": 45,
        "15_18_T_INTERSECTION_MAJOR_ROAD_AHEAD": 45,
        "15_19_MAJOR_ROAD_AHEAD": 45,
        "15_20_STAGGERED_INTERSECTION": 45,
        "15_21_MERGING_TRAFFIC": 45,
        "15_22A_MERGING_TRAFFIC_AHEAD_FROM_RIGHT": 45,
        "15_22_MERGING_TRAFFIC_AHEAD_FROM_LEFT": 45,
        "15_23_NARROW_ROAD_AHEAD": 45,
        "15_24_ROAD_WIDENS": 45,
        "15_25_NARROW_BRIDGE_AHEAD": 45,
        "15_26_STEEP_ASCENT": 45,
        "15_27_STEEP_DESCENT": 45,
        "15_28_REDUCED_CARRIAGEWAY_LEFT_LANE_REDUCED": 45,
        "15_29_REDUCED_CARRIAGEWAY RIGHT LANES REDUCED": 45,
        "15_29_REDUCED_CARRIAGEWAY_RIGHT_LANES_REDUCED": 45,
        "15_29_REDUCED_CARRIAGEWAY_RIGHT_LANE_REDUCED": 45,
        "15_30_START_OF_DUAL_CARRIAGEWAY": 45,
        "15_31_END_OF_DUAL_CARRIAGEWAY": 45,
        "15_32_GAP_IN_MEDIAN": 45,
        "15_33_PEDESTRIAN_CROSSING": 45,
        "15_34_SCHOOL_AHEAD": 45,
        "15_35_BUILT_UP_AREA": 45,
        "15_36_TWO_WAY_OPERATION": 45,
        "15_41_TRAFFIC_DIVERSION_ON_DUAL_CARRIAGEWAY": 45,
        "15_42_PEOPLE_AT_WORK": 45,
        "15_43_DANGER_WARNING": 45,
        "15_47_CYCLE_ROUTE_AHEAD": 45,
        "15_48_DANGEROUS_DIP": 45,
        "15_49_SPEED_BREAKER": 45,
        "15_50_RUMBLE_STRIP": 45,
        "15_57_OVERHEAD_CABLES": 45,
        "15_60_BARRIER": 45,
        "15_65_FALLING_ROCKS": 45,
        "15_66_CATTLE_CROSSING": 45,
        "15_67_WILD_ANIMALS": 45,
        "15_71_GUARDED_RAILWAY_CROSSING": 45,
        "15_72_CRASH_PRONE_AREA_AHEAD": 45,
        "15_73_U_TURN_AHEAD": 45,
        "15_74_SINGLE_CHEVRON": 45,
        "15_76_DOUBLE_CHEVRON": 45,
        "15_77_TRIPLE_CHEVRON": 45,
        "15_78_OBJECT_HAZARD_LEFT": 45,
        "15_79_OBJECT_HAZARD_RIGHT": 45,
        "15_80_TWO_WAY_OBJECT_HAZARD_MARKER": 45,
        "16_01A_INCLUSION_OF_CAUTIONARY_AND_REGULATORY_SIGNS_IN_ADVANCE_DIRECTION_SIGNS": 45,
        "16_01_STACK_TYPE_ADVANCE_DIRECTION_SIGN": 45,
        "16_02_MAP_TYPE_ADVANCE_DIRECTION_SIGN": 45,
        "16_03_MAP_ADVANCE_DIRECTION_SIGN_ON_ROUNDABOUT": 45,
        "16_04_FLAG_TYPE_DIRECTION_SIGN": 45,
        "16_05_REASSURANCE_SIGN": 45,
        "16_06_PLACE_IDENTIFICATION_SIGN": 45,
        "16_07_TRUCK_LAY_BY_SIGN": 45,
        "16_08_TOLL_BOOTH_AHEAD_SIGN": 45,
        "16_10_GANTRY_MOUNTED_ADVANCE_DIRECTION_SIGN_AHEAD_OF_A_GRADE_SEPARATED_JUNCTION": 45,
        "16_11_GANTRY_MOUNTED_ADVANCE_DIRECTION_AHEAD_OF_A_AT_GRADE_JUNCTION": 45,
        "16_12_ADVANCE_DIRECTION_SIGNS_FOR_AN_INTERCHANGE": 45,
        "16_15_EXPRESSWAY_AHEAD_SIGN": 45,
        "16_16_GANTRY_MOUNTED_ADVANCE_DIRECTION_SIGN_AHEAD_OF_FLYOVER_IN_URBAN_CITY_ROADS": 45,
        "17_01_EATING_PLACE": 45,
        "17_03_RESTING_PLACE": 45,
        "17_05_TOILET": 45,
        "17_06_FILLING_STATION": 45,
        "17_07_HOSPITAL": 45,
        "17_08_EMERGENCY_SOS_FACILITY": 45,
        "17_09_U_TURN_AHEAD": 45,
        "17_13_POLICE_STATION": 45,
        "17_32_EXIT_RAMP_FOR_EXPRESSWAY": 45,
        "17_33_EXPRESSWAY_SYMBOL": 45,
        "17_35_BUS_STOP": 45,
        "17_43_EMERGENCY_HELPLINE_NUMBER": 45,
        "17_46_REST_AND_SERVICE_AREA_SIGN": 45,
        "20_04_VEHICLE_CATEGORY_AND_SPEED_WISE_LANE_DEDICATION_INFORMATION_SIGNS": 45,
        "22_01_STATE_HIGHWAY_ROUTE_MARK_SIGN": 45,
        "22_02_NATIONAL_HIGHWAY_ROUTE_MARKER_SIGN": 45,
        "24_02_LANDMARK_IDENTIFICATION_SIGN": 45,
        "25_01_TOLL_PLAZA_AHEAD_OVERHEAD_CANTILEVER_SIGN": 45,
        "25_02_TOLL_LANE_INFORMATION_OVERHEAD_SIGN": 45,
        "25_03_TOLL_PLAZA_CANOPY_SIGN": 45,
        "ALLIGATOR_CRACK": 45,
        "ARROW_MARKING": 45,
        "BLEEDING": 45,
        "BLOCKED_DRAINAGE": 45,
        "BLOCKED_KERB_DRAINAGE": 45,
        "CATTLE": 45,
        "CCTV_CAMERA": 45,
        "CHEVRON_MARKING": 45,
        "CORNER_CRACK": 45,
        "DAMAGED_ANTI_GLARE": 45,
        "DAMAGED_ATTENUATORS": 45,
        "DAMAGED_CONCRETE_BARRIER": 45,
        "DAMAGED_COVER_SLABS_OVER_DRAIN": 45,
        "DAMAGED_DELINATORS": 45,
        "DAMAGED_FOOTPATH": 45,
        "DAMAGED_KERB": 45,
        "DAMAGED_MANHOLE": 45,
        "DAMAGED_METAL_BEAM_CRASH_BARRIER": 45,
        "DAMAGED_PAVERBLOCK": 45,
        "DAMAGED_PEDESTRIAN_GUARD_RAIL": 45,
        "DAMAGED_POLES": 45,
        "DAMAGED_RUMBLE_STRIPS": 45,
        "DAMAGED_R_O_W_PILLAR": 45,
        "DAMAGED_SIGN": 45,
        "DAMAGED_SOLAR_BLINKER": 45,
        "DAMAGED_SPEED_BREAKER": 45,
        "DIAGONAL_CRACK": 45,
        "DIAGONAL_MARKING": 45,
        "DUST": 45,
        "EDGE_CRACK": 45,
        "EDGE_DROP": 45,
        "ENCROACHMENT": 45,
        "FACILITY_MARKING": 45,
        "FADED_ARROW_MARKING": 45,
        "FADED_CHEVRON_MARKING": 45,
        "FADED_CONCRETE_BARRIER": 45,
        "FADED_DIAGONAL_MARKING": 45,
        "FADED_EDGE_MARKING": 45,
        "FADED_GUARD_RAIL": 45,
        "FADED_KERB": 45,
        "FADED_LANE_MARKING": 45,
        "FADED_SIGN": 45,
        "FADED_ZEBRA_CROSSING": 45,
        "GAP_IN_MEDIAN_VEGETATION": 45,
        "GARBAGE": 45,
        "GUARD_POSTS": 45,
        "KERB_VIOLATION": 45,
        "KM_STONE": 45,
        "LANE_MARKING": 45,
        "MAJOR_LONGITUDINAL_CRACK": 45,
        "MANHOLE": 45,
        "MINOR_LONGITUDINAL_CRACK": 45,
        "MISSING_COVER_SLABS_OVER_DRAIN": 45,
        "MISSING_PAVERBLOCK": 45,
        "MISSING_STUDS": 45,
        "OBSTRUCTED_SIGN": 45,
        "OVERFLOWING_DAMAGED_DUSTBIN": 45,
        "PATCH": 45,
        "PAVERBLOCK": 45,
        "POTHOLE": 45,
        "RAVELING": 45,
        "RAVELLING": 45,
        "REFLECTION_CRACK": 45,
        "ROAD": 45,
        "RUTTING": 45,
        "R_O_W_PILLAR": 45,
        "SLIPPAGE": 45,
        "SOLAR_BLINKER": 45,
        "SOS_FACILITY": 45,
        "SPEED_DISPLAY_BOARD": 45,
        "TRANSVERSE_CRACK": 45,
        "UNAUTHORIZED_MEDIAN_OPENING": 45,
        "UNAUTHORIZED_SIGN_BOARDS": 45,
        "UNPAVED_ROAD": 45,
        "VEGETATED_PAVEMENT": 45,
        "VEGETATION_GROWTH_ON_SHOULDERS": 45,
        "VEGETATION_KERB": 45,
        "VEGETATION_MBCB": 45,
        "VEGETATION_OBSTRUCTION_AT_POSTS": 45,
        "VEGETATION_SIGN": 45,
        "WATER_LOGGING": 45,
        "WATER_STAGNATION": 45
    }



## classes tracking values 
TRACKING_INFO = {
    "maxDisappeared": 10,
    "maxDistance": 150,
    "dot": 20
}

## extra settings 
EXTRA_SETTINGS = {
    "add_time": True,
    "subtract_time": False,
    "same_time": False,
    "upload_to_s3": True,
    "blur_background": False,
    "download_video_files": True,
    "process_videos": True,
    "clear_storage": False,
    "Add_ndd_headers": True
}

# ==========================
#  LOGGING CONFIGURATION
# ==========================

LOG_FILE = "process_log.txt"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==========================
#  PAYLOAD BUILDER
# ==========================
def build_payload(survey_id, road_id):
    return {
        "surveyId": str(survey_id),
        "roadId": str(road_id),
        "api_url": API_URL,
        "selected_model": SELECTED_MODEL,
        "model_path": MODEL_PATH,
        "selected_classes": SELECTED_CLASSES,
        "sensitivity": SENSITIVITY,
        "model_settings": {
            "conf_info": CONF_INFO,
            "tracking_info": TRACKING_INFO
        },
        "extra_settings": EXTRA_SETTINGS
    }

# =========================
# ROUND-ROBIN DISTRIBUTION
# ==========================
def process_roads(survey_id, road_ids):
    headers = {API_KEY_NAME: API_KEY, "Content-Type": "application/json"}
    server_cycle = itertools.cycle(SERVERS)  # Round-robin server selection

    for road_id in road_ids:
        payload = build_payload(survey_id, road_id)
        server = next(server_cycle)

        try:
            response = requests.post(server, headers=headers, data=json.dumps(payload), timeout=60)

            if response.status_code == 200:
                print(f"[SUCCESS] RoadID {road_id} -> {server}")
                logging.info(f"SUCCESS: RoadID {road_id} processed by {server}")
            else:
                # Retry on next available server
                print(f"[FAIL] RoadID {road_id} failed on {server}, retrying...")
                logging.error(f"FAIL: RoadID {road_id} failed on {server} (Status: {response.status_code}) Response: {response.text}")

                retry_server = next(server_cycle)
                retry_response = requests.post(retry_server, headers=headers, data=json.dumps(payload), timeout=60)
                if retry_response.status_code == 200:
                    print(f"[RETRY SUCCESS] RoadID {road_id} -> {retry_server}")
                    logging.info(f"RETRY SUCCESS: RoadID {road_id} processed by {retry_server}")
                else:
                    print(f"[RETRY FAIL] RoadID {road_id} also failed on {retry_server}")
                    logging.error(f"RETRY FAIL: RoadID {road_id} failed on {retry_server} (Status: {retry_response.status_code}) Response: {retry_response.text}")

        except requests.exceptions.RequestException as e:
            print(f"[ERROR] Exception while processing RoadID {road_id} on {server}: {e}")
            logging.exception(f"Exception while processing RoadID {road_id} on {server}")

# ==========================
# 🏃 ENTRY POINT
# ==========================
if __name__ == "__main__":


    ## add survey id here 

    survey_id = 2
    
    # add road ids here 
    road_ids = list(range( 5, 7))
    # road_ids = [ 21]


    print(f"Processing {len(road_ids)} roads across {len(SERVERS)} servers...")
    process_roads(survey_id, road_ids)
    print(f"Processing completed. Logs saved to {LOG_FILE}")
