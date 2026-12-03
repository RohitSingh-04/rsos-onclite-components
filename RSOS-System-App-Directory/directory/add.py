from .schema import AppSchema
from .json_handler import get_directory, find_all, write_json

def add_app(app_data: AppSchema) -> int:

    all_apps = get_directory()

    # Replace every entry for the same package.
    occurences = find_all(app_data, all_apps)
    if occurences:
        for index in occurences:
            all_apps[index] = app_data
        if len(occurences) > 1:
            all_apps = [app for index, app in enumerate(all_apps)
                        if index == occurences[0] or app.package_name != app_data.package_name]
    else:
        all_apps.append(app_data)
       
    write_json(all_apps)
    return len(occurences) if occurences else 1
