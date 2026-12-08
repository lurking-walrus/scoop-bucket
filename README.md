# lurking-walrus/scoop-bucket

[Scoop](https://scoop.sh) manifests for [JobiWobi](https://jobiwobi.com).

```powershell
scoop bucket add jobiwobi https://github.com/lurking-walrus/scoop-bucket
scoop install jobiwobi
jobiwobi login
```

`bucket/jobiwobi.json` is generated for every CLI release by the JobiWobi release
workflow. The release pushes it to a `release/*` branch, and
`.github/workflows/release-pr.yml` opens a pull request that merges on its own
once CI passes. Don't edit it by hand: the next release overwrites it.

## License

The manifest files in this repository are licensed under the [MIT License](LICENSE). The software they install has its own license; see each project for its terms.
