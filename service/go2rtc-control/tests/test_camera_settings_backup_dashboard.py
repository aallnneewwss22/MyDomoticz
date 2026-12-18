import unittest
from pathlib import Path

ROOT = Path(__file__).parents[3]
DASHBOARD_DIR = ROOT / "dashboard"
DASHBOARD_FILES = sorted(
    DASHBOARD_DIR.glob("maison-dashboard-v*.html"),
    key=lambda path: int(path.stem.rsplit("-v", 1)[1]),
)
DASHBOARD = DASHBOARD_FILES[-1]
DASHBOARD_VERSION = DASHBOARD.stem.rsplit("-v", 1)[1]
LAUNCHER = DASHBOARD_DIR / f"maison-v{DASHBOARD_VERSION}.html"


class CameraSettingsBackupDashboardTests(unittest.TestCase):
    def test_dashboard_exposes_independent_camera_backup_controls(self):
        html = DASHBOARD.read_text(encoding="utf-8")
        for element_id in (
            "camera-settings-backup-name", "camera-settings-backup-list",
            "camera-settings-backup-refresh", "camera-settings-backup-save",
            "camera-settings-backup-preview-button", "camera-settings-backup-restore",
            "camera-settings-backup-delete", "camera-settings-backup-preview",
        ):
            self.assertIn('id="' + element_id + '"', html)
        self.assertIn("/api/camera-settings-backups", html)
        self.assertIn("La bibliothèque commune de profils", html)
        self.assertIn("ptz-orientation", html)
        self.assertIn("data.session_conflicts.length", html)

    def test_camera_backup_uses_bearer_token_not_recovery_session(self):
        html = DASHBOARD.read_text(encoding="utf-8")
        start = html.index("async function cameraSettingsBackupRequest")
        end = html.index("function selectedCameraBackupName", start)
        helper = html[start:end]
        self.assertIn('Authorization: "Bearer " + token', helper)
        self.assertNotIn("recoverySessionToken", helper)

    def test_general_settings_backup_includes_card_scale_and_page_name_associations(self):
        html = DASHBOARD.read_text(encoding="utf-8")
        start = html.index("function collectSettingsBackup()")
        end = html.index("function validateSettingsBackup(data)", start)
        collector = html[start:end]
        self.assertIn('cardPressScale: $("card-press-scale").value', collector)
        self.assertIn('pageNames: JSON.stringify(draftPageNames)', collector)
        self.assertIn("cardPressScale: CARD_PRESS_SCALE_STORAGE_KEY", html)

    def test_versioned_launcher_targets_latest_dashboard(self):
        launcher = LAUNCHER.read_text(encoding="utf-8")
        self.assertIn(
            f'href="/templates/maison-dashboard-v{DASHBOARD_VERSION}.html"',
            launcher,
        )


if __name__ == "__main__":
    unittest.main()
