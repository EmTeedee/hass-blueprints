# Game loading bonus

Slow-loading games use up screen time set with Microsoft Family Safety. This automation
blueprint gives the loading time back.

[![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FEmTeedee%2Fhass-blueprints%2Fblob%2Fmain%2Fgame-loading-bonus%2Fload_bonus.yaml)

It is one half of [ms-family-loadtime](https://github.com/EmTeedee/ms-family-loadtime): a
Windows service and a small mod per game measure the loading time on the gaming PC and publish
it over MQTT; this blueprint adds it to the child's screen time. It does nothing on its own.

## Requirements

* Home Assistant 2024.10 or later with the MQTT integration.
* [HAFamilySafety](https://github.com/noiwid/HAFamilySafety) (unofficial), set up for the child.
* The service and game mods from ms-family-loadtime on each gaming PC.

## Setup

1. Set up the PC, the games and the MQTT user as described in
   [ms-family-loadtime](https://github.com/EmTeedee/ms-family-loadtime#setup).
2. Import this blueprint with the button above.
3. Create one text helper per child (**Settings > Devices & services > Helpers > Create
   helper > Text**) with a maximum length of 255, or in YAML as in
   [configuration.yaml](https://github.com/EmTeedee/ms-family-loadtime/blob/main/homeassistant/configuration.yaml).
4. Create one **Game loading bonus** automation per child
   ([YAML example](https://github.com/EmTeedee/ms-family-loadtime/blob/main/homeassistant/automations.yaml)):

   | Input | Value |
   | --- | --- |
   | Account names | The child's Microsoft account e-mail, or `COMPUTER\name` without one. One entry per name. |
   | Windows Allowed Now | The child's sensor from HAFamilySafety. |
   | Sunday to Saturday limit | The child's seven limit numbers from HAFamilySafety (Windows). |
   | Bonus state | The text helper from step 3, one per child. |
   | Most bonus per day | Default 45 minutes. |
   | Most bonus per load | Default 15 minutes. |

5. Test it: raise a limit by hand and check that the PC picks it up mid-session, then grant an
   extension, let a game load and check that the end of the extension moves.

One automation per child covers every computer that child plays on.

## How it works

Loading time is added up over the day and rounded to the nearest 15 minutes: 15 minutes are
granted after 7.5 minutes of loading, then 15 more after 22.5, and so on up to the daily cap.

The bonus moves the end of a running extension, or else raises today's limit and takes that
back after midnight. Limits are only set in Family Safety. HAFamilySafety reads from Microsoft
every few minutes, so a change you made just before a load can be overwritten.

## Status

Experimental. Tested in a throwaway Home Assistant with a stand-in for HAFamilySafety, not
with the real integration.
