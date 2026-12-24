#!/usr/bin/env python3
"""Makes Termux ready for SmartShelf: change.py <termux-app folder>

A new Termux then starts with allow-external-apps on and asks for storage, so nobody has to paste anything. It changes
one file and stops with an error, changing nothing, when Termux's code no longer looks as expected.
"""
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "app/src/main/java/com/termux/app/TermuxInstaller.java"
code = path.read_text(encoding="utf-8")

DONE = '''Logger.logInfo(LOG_TAG, "Bootstrap packages installed successfully.");'''
FINISH = "activity.runOnUiThread(whenDone);"
NEXT = "    public static void showBootstrapErrorDialog("

at = code.find(DONE)
finish = code.find(FINISH, at)
if "allowExternalApps" in code:
    sys.exit("Already done.")
if code.count(DONE) != 1 or code.count(NEXT) != 1 or finish < 0 or finish - at > 400:
    sys.exit("TermuxInstaller.java has changed, so SmartShelf's change needs a new look.")

code = code[:finish] + '''allowExternalApps();
                    activity.runOnUiThread(() -> {
                        whenDone.run();
                        // SmartShelf: ask for storage, the way the termux-setup-storage command does.
                        activity.sendBroadcast(new android.content.Intent("com.termux.app.reload_style")
                            .setPackage(activity.getPackageName()).putExtra("com.termux.app.reload_style", "storage"));
                    });''' + code[finish + len(FINISH):]

code = code.replace(NEXT, '''    /**
     * SmartShelf: a new Termux starts with allow-external-apps on. An app still needs the "Run commands in Termux
     * environment" permission, which Android asks the user about. The line can be taken out of
     * ~/.termux/termux.properties, and a file that's already there is left as it is.
     */
    private static void allowExternalApps() {
        java.io.File properties = new java.io.File(TermuxConstants.TERMUX_HOME_DIR_PATH + "/.termux/termux.properties");
        java.io.File dir = properties.getParentFile();
        if (properties.exists() || (!dir.isDirectory() && !dir.mkdirs())) return;
        try (java.io.FileOutputStream out = new java.io.FileOutputStream(properties)) {
            out.write("allow-external-apps = true\\n".getBytes(java.nio.charset.StandardCharsets.UTF_8));
        } catch (Exception e) {
            Logger.logStackTraceWithMessage(LOG_TAG, "Couldn't write termux.properties", e);
        }
    }

''' + NEXT)
path.write_text(code, encoding="utf-8")
print("Changed " + str(path))
