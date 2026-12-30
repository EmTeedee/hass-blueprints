# Blueprints

* Removing or renaming an input, or changing its value format, breaks existing automations.
  Add inputs with a default instead.
* If a blueprint needs a recent Home Assistant feature, set
  `blueprint.homeassistant.min_version`.
* There is no CI: check behaviour in a running Home Assistant and say in the pull request
  if you did not.
