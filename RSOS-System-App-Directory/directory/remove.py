from .json_handler import get_directory, find_all, find_one, write_json
from .schema import AppSchema

def remove_one(app_data: AppSchema) -> bool:

    all_apps = get_directory()
    first_app_index = find_one(app_data, all_apps)

    if first_app_index is not None:
        all_apps.pop(first_app_index)
        write_json(all_apps)
        return True
    # not found app to remove
    else:
        return False

def remove_all(app_data: AppSchema) -> int:
    all_apps = get_directory()
    
    new_apps = [app for app in all_apps if app != app_data]
    removed = len(all_apps) - len(new_apps)
    if removed:
        write_json(new_apps)
    return removed