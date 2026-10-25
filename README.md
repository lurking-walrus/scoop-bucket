# kornsour/scoop-bucket

[Scoop](https://scoop.sh) manifests for [JobiWobi](https://jobiwobi.com).

```powershell
scoop bucket add jobiwobi https://github.com/kornsour/scoop-bucket
scoop install jobiwobi
jobiwobi login
```

`bucket/jobiwobi.json` is generated for every CLI release by the JobiWobi release
workflow. Don't edit it by hand: the next release overwrites it.
