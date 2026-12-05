---
title: Troubleshooting On-Screen Keyboard Issues
icon: material/wrench-clock
tags:
 - on-screen-keyboard
---

## The On-Screen keyboard does not show

This can have multiple reasons:

- The application you use isn't aware that you're using an on-screen
  keyboard. This can happen with X11 applications and older Qt
  apps. In this case hit the white pill in Phosh's bottom bar to
  unfold the keyboard manually.

- The on-screen keyboard is disabled. Make sure that the *Enable On
  Screen Keyboard" setting is enabled in the *On Screen Keyboard*
  panel of the mobile settings application.

- Some tabets expose a keyboard device but don't have an actualy
  physical keyboard. In this case make sure to enable the *Ignore
  hardware keyboard* setting in the *On Screen Keyboard* panel of the
  mobile settings application.

## The On-Screen keyboard is too large / too small

The automatic scaling of the on-screen keyboard can be adjusted in the
*On Screen Keyboard* panel of the mobile settings application:

{{ peertube("bt79rAL3oUPJd4KmyTcW2k") }}
