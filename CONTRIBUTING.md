# Contributing

Thanks for helping! Pull requests are welcome.

This project is released under the [MIT License](LICENSE). By contributing you confirm that
you wrote the contribution or have the right to submit it, and that it is licensed under the
same terms.

## Blueprints

* One folder per blueprint (`kebab-case`), holding the YAML file and a `README.md` with an
  import button.
* Set `source_url` to the file's URL on `main`, so Home Assistant can re-import it.
* Do not rename or move a published blueprint: it breaks re-import for its users.
* Try changes in a real Home Assistant before opening a pull request.
* Add new blueprints to the table in the top-level README.
* Add sample inputs in `.github/test-inputs/<folder>.yaml`.

CI checks all of this and validates each blueprint, filled with its sample inputs, with Home
Assistant's own code. To run it locally:

```
docker build -t ha-check .github
docker run --rm -v "$PWD:/repo:ro" ha-check python /repo/.github/scripts/check.py
```

## AI use policy

Use whatever tools you like, including AI assistants. You remain the author: review and
understand what you submit.

Every pull request description must state clearly and completely:

* which AI tools you used (ideally also the model and provider), and
* what you used them for.

This is about significant parts of a pull request being generated or reworked by AI, in
code or documentation. Code completion (even AI powered) and spell checking do not count.
If you used no AI, say so or write "none".

Modelled on the
[AI policy for pull requests of Opencast](https://docs.opencast.org/develop/developer/participate/development-process/).
