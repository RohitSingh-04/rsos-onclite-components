# RSOS System App Directory

The RSOS System App Directory is a centralized catalog of applications available for RSOS. It provides the app metadata and download URLs used by [RSOS Updater](https://github.com/RohitSingh-04/RSOS-Updater/) to:

- list available applications;
- display app names, categories, versions, icons, and release dates; and
- download and install the selected APK.

## App Catalog

The catalog is stored in [`RSOS-System-App-Directory/app.json`](RSOS-System-App-Directory/app.json).

Each app entry contains:

| Field | Description |
| --- | --- |
| `app_name` | Display name shown in RSOS Updater |
| `package_name` | Android application package name |
| `latest_version` | Human-readable latest version |
| `latest_version_code` | Android numeric version code |
| `category` | App category: `General`, `System`, `User`, or `Utility` |
| `is_system` | Whether the app is treated as a system app |
| `release_date` | Release date |
| `url` | Direct APK download URL |
| `icon_url` | App icon URL |

Example:

```json
{
  "app_name": "RSOS Updater",
  "package_name": "com.rsos.rsosupdater",
  "latest_version": "1.0.1",
  "latest_version_code": 2,
  "category": "General",
  "is_system": false,
  "release_date": "02/12/2026",
  "url": "https://github.com/RohitSingh-04/RSOS-Updater/releases/download/v1.0.0/RSOS-Updater.apk",
  "icon_url": "https://github.com/RohitSingh-04/RSOS-Updater/blob/main/app/src/main/ic_launcher-playstore.png"
}
```

## Updating the Directory

Run the directory updater from the repository root:

```powershell
python RSOS-System-App-Directory/main.py
```

The interactive utility supports:

1. adding or updating an app;
2. removing one matching app;
3. removing all matches; and
4. exiting.

The app is identified by its Android package name. When an app with the same package name is added again, the existing entry is updated instead of creating a duplicate.

## JSON Format

Keep entries as an array of app objects in `app.json`. Android package names must use a valid dotted package format, for example `com.example.app`.

Release dates may use either `DD/MM/YYYY` or `YYYY-MM-DD`. Version codes must be positive integers, and all URLs must be valid HTTP or HTTPS URLs.

## How RSOS Updater Uses the Directory

[RSOS Updater](https://github.com/RohitSingh-04/RSOS-Updater/) reads the app directory, presents the available entries by category and app name, compares version information, and downloads the APK from an entry's `url` field when installation is requested.

## Contributing

1. Fork the repository.
2. Add or update an entry in `RSOS-System-App-Directory/app.json`.
3. Verify the package name, version code, APK URL, and icon URL.
4. Open a pull request with details about the app and release.