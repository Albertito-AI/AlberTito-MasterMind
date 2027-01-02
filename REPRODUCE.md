# Weighted coherence · Reproducibility exercise

**Two readings point in opposite directions. One has three times the weight of the other. What strength remains?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/AlberTito-MasterMind/tree/919772cf036bfc3f24971f658b3348859117f46f). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Divide the length of the weighted sum by the sum of the weights. The result is one half. Multiplying both weights by a positive constant leaves it unchanged.

**Boundary of the conclusion**
An exactly cancelling pair has no unique mean direction.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/AlberTito-MasterMind/blob/919772cf036bfc3f24971f658b3348859117f46f/README.md)
- [rif-project/README.md](https://github.com/Albertito-AI/AlberTito-MasterMind/blob/919772cf036bfc3f24971f658b3348859117f46f/rif-project/README.md)
- [rif-project/ethics/DATA_GOVERNANCE.md](https://github.com/Albertito-AI/AlberTito-MasterMind/blob/919772cf036bfc3f24971f658b3348859117f46f/rif-project/ethics/DATA_GOVERNANCE.md)

## Compare the workflow

Recover circular mean length from one minus circular variance for the same phase arrays. Repeat observations for integer weights.

Use [SciPy circvar](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.circvar.html) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Maximum absolute difference per reduction axis and paired median elapsed time for unweighted inputs.
- **Scope** An independent sine and cosine sum checks cancellation. No biological interpretation is tested.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
42d2d5ffc9cae06a4e55ee88921ad8c651a8a53870bb6e8f003cef100046eff1  README.md
8e68f5224cff73933bafca62ba2620ffd5bb3017332612b47e8c98585fd3a03e  rif-project/README.md
0ba45e72245366d4c3de3656476bb4b31b92959ab8ac7881ee140fd4703c1748  rif-project/ethics/DATA_GOVERNANCE.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
