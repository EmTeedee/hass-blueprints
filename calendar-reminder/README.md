# Calendar reminder

An automation blueprint that works with **any** calendar entity
([Stundenplan](https://github.com/EmTeedee/hass-stundenplan), WebUntis, iCal, ...).

[![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FEmTeedee%2Fhass-blueprints%2Fblob%2Fmain%2Fcalendar-reminder%2Fcalendar_reminder.yaml)

It looks at today or tomorrow, and for each rule (`calendar`, `match` regex, `text`) that
finds a matching event it adds an entry to a list. The entries are joined into a message
(`Einpacken: {items}`) and your actions run, e.g. a phone notification and a TTS
announcement using `{{ message }}`. If no rule matches, nothing happens.
