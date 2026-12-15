# Patchwork: Cross-Mod Compatibility Packs

Patchwork makes Satisfactory mods work together through small, conditional data patches. Its mod
reference is `KPatchwork`.

## What Patchwork changes

A pack changes recipes or adds assets only when its required combination of mods is loaded. For
example, a SatisfactoryPlus + RSS pack can update RSS recipes to use SatisfactoryPlus items. Each
pack handles one compatibility case in readable YAML files.

Current packs, required mods, versions, maintainers, and affected content appear on the
[ficsit.app mod page](https://ficsit.app/mod/KPatchwork). Satisfactory Mod Manager installs
KDataForge with Patchwork.

## Industrial Evolution and existing factories

The full Industrial Evolution pack adds 16 upgraded machines through MAM research. It requires
Industrial Evolution 1.6.6 or later in the 1.x series, MkPlusLibs 1.3.10 or later in the 1.x
series, Satisfactory Plus, KLib and AB_FluidExtras. Use matching builds of Patchwork,
Satisfactory Plus and KDataForge on the host and all clients.

Keep a separate backup before switching from the standalone MkPlusSFPlus patch. The built-in
pack stays inactive while that patch is installed. Remove only the standalone patch and keep
Industrial Evolution and its dependencies. Test a copy of the world before replacing a save.
Check the machines, stored contents, connected belts and pipes, upgrades and blueprints.
The migration covers the old building, descriptor, recipe and hologram classes. It does not
redirect the old plugin as a whole.

## Using SatisfactoryPlus with designers and stations

With SatisfactoryPlus 2026.4.826 or later, install Patchwork and the base mods you use.
Progressive Blueprinters requires version 1.5.0 or later in the 1.x series. Modular Stations
requires 2.0.7 or later in the 2.x series. Each integration works independently.

Back up your save before switching. Keep the base mods installed and remove the standalone
ProgPrintersSFPlus and ModularStationsSFPlus patches before loading the save. Patchwork
already includes both packs under those names. Installing a second copy can cause one
of the packs to be skipped.

## SatisfactoryPlus meters, building parts and water pumps

With SatisfactoryPlus 2026.4.826 or later, install any of these base mods alongside Patchwork.
Each row works independently.

| Base mod | When you can build it |
| --- | --- |
| Throughput Counter and Limiter (1.8.0 or later in 1.x) | Buy the belt counter in Tier 2 with bronze plates, tinned wire and cable. The pipe meter comes with Factory Infrastructure Mk.2 in Tier 4. |
| Architecture + 01 (3.0.5 or later in 3.x, with JeanMichelCommonlib 3.0.3) | Buy the first set in Tier 1 with concrete, iron sheets and glass. Grip metal floors follow with Basic Steel Production and asphalt floors with Oil Processing. |
| Extreme Water Pump (2.1.6 or later in 2.x) | Pipeline Engineering Mk. 3 unlocks the four-outlet pump without a second purchase. |

## Contribute a compatibility pack

Development happens in the public [KPatchwork repository](https://github.com/Satisfactory-KMods/KPatchwork).
Anyone can contribute a pack through a pull request. CI lints and packages changes made inside the
author's own pack and may merge them automatically. Push and manual release checks publish only when
packaged content has changed since the latest Git tag. Repository CI also rebuilds the ficsit.app
page from current pack manifests.

The main contribution area is `DataForge/`:

```text
DataForge/
  <category>/
    <pack-name>/
      pack.yml
      *.yml
```

To add or update a pack:

1. Create or edit the pack directory under `DataForge/`.
2. Keep `pack.yml` complete. Write its player-facing `description` and list every maintainer in the
   `contributer` field.
3. Put the actual data changes in focused YAML files next to `pack.yml`.
4. Explain which mod combination the pack supports.
5. Add optional player-facing release notes below `## Changelog` in the pull-request description.
6. Run the repository lint before opening the pull request using the canonical Rust `kdf` CLI
   from [kdataforge-tools](https://github.com/Satisfactory-KMods/kdataforge-tools):

```text
kdf lint DataForge --format github
```

CI builds and runs `kdf lint` from `Satisfactory-KMods/kdataforge-tools`. `.kdf-editor.toml`
configures `ci/schemas` with schema override enabled; the repository-local
`ci/schemas/pack.schema.yml` extends the pack schema with the required player-facing
`description` used to generate the mod page.

Keep the existing property-operation list syntax in KPatchwork packs:

```yaml
properties:
  - path: mDisplayNameOverride
    value: false
```

Do not migrate KPatchwork packs to property mappings.

Changes to shared tooling, CI, or `KPatchwork.uplugin` metadata should be kept separate from pack
content where possible and require maintainer review.

## Layout

```text
KPatchwork.uplugin
DataForge/
  **/
    <pack-name>/
      pack.yml
      *.yml
```

Each pack lives below `DataForge/`. Its `pack.yml` must contain one or more contributor GitHub logins
in the intentionally stable field `contributer`:

```yaml
ref: MyPack
name: My Pack
version: 1.0.0
description: Explains player-facing compatibility changes supplied by this pack.
contributer:
  - github-user
  - another-user
enabled: true
```

Every pack is linted in CI. Pull requests that only change packs owned by the pull-request author may
auto-merge after CI passes. Changes to another contributor's pack, plugin metadata, or repository
configuration require an explicit maintainer approval. Changes to the `contributer` field always
require explicit maintainer approval, including changes that add the pull-request author.

CI creates a release ZIP containing identical `KPatchwork.uplugin`, `DataForge/`, and `Config/`
trees under `Windows/`, `LinuxServer/`, and `WindowsServer/` (excluding `Config/Alpakit.ini`) and
generates `CHANGELOG.md` from latest Git tag through current `main`.
Text below `## Changelog` in included pull requests is copied into the GitHub and ficsit.app
changelogs. The section ends at the next level-one or level-two heading; an empty section is ignored.
Push and manual release checks compare those packaged paths against the latest tag. A detected change receives
`<year>.<quarter>.<CI-build-number>`, creates a GitHub Release with ZIP and changelog, and uploads
through ficsit-CLI. Feature-branch pushes never release directly.

CI renders `.github/ficsit-description.template.md` with every enabled pack's name, description,
required mods, version, maintainers, and current YAML content groups. On `main` pushes and manual
runs, Patchwork updates its own ficsit.app metadata and full description through the API. The main
modding repository no longer owns this page. Render it locally without publishing:

```text
uv run --locked ci/ficsit_page.py --root . --output dist/FICSIT_DESCRIPTION.md
```

## Contributing

Direct pushes to `main` are disabled. Create a branch, make changes, and open a pull request. See
[CONTRIBUTING.md](CONTRIBUTING.md).
