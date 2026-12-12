---
title: Installing Waydroid
icon: material/store
tags:
  - apps
  - android
  - waydroid
---

> [!NOTE]
> We're currently in the process of streamlining the Waydroid
> installation and making it more user friendly.

![Terminal App Icon](images/org.gnome.Terminal.svg){ align=left width="15%" }

Waydroid can be used to run some Android[^1] applications. To install
it you currently need to resort to the console. Open the console
application, then type the following commands and confirm each one
by hitting `Return`:

```sh
run0 updatectl enable waydroid
run0 updatectl update
```

This insalls the Waydroid runtime. You now need to install an
Android OS image and an app store like F-Droid.

```sh
waydroid init --images_path=$HOME/.waydroid
busybox wget https://f-droid.org/F-Droid.apk
waydroid app install F-Droid.apk
```

![F-Droid Icon](images/F-Droid.svg){ align=left width="15%" }

Afterwards you'll see the F-Droid icon in the application grid
and can use it to install further Android applications.

[^1]: Several applications need services or hardware support currently unavailable in Waydroid or the Android image
