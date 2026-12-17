# Understudy

A two-person scene can require a three-person company. Understudy finds the smallest cast for a sequence of self-contained stage directions, including any scenes required for costume changes.

## Try a triangle

Call `plan("demo1", payload)` with the following JSON encoded as a string.

```json
{
  "roles": [
    "Ada",
    "Bo",
    "Cy"
  ],
  "scenes": [
    "Ada and Bo enter together.",
    "Bo joins Cy on stage. Ada is absent.",
    "Ada stands beside Cy."
  ],
  "gap": 0
}
```

Each pair shares a scene. Ada, Bo and Cy therefore need three distinct actors even though the largest scene has two people. Remove the last scene and Ada can double as Cy with gap 0. With gap 1 that switch requires an intervening scene.

## How doubling works

Validators independently identify physical appearances. A mention or recorded voice does not count. Sorting names within each scene tolerates order differences while preserving exact scene membership. Every roster role must appear. Null scenes and duplicate entries fail validation.

The contract builds a conflict edge whenever different roles appear at most gap scenes apart. It tries increasing actor limits starting at the largest scene. Backtracking explores assignments in roster order, introducing one new numeric label at a time. Renaming actors cannot change feasibility, so the first solution is minimal. The result includes the conflict graph and a witness assignment.

Give 2–8 unique ASCII letter names up to 24 characters, 1–16 scenes and a gap of 0–3. Each scene is a single simultaneous block. Split mid-scene entrances into separate blocks. The model has no memory of earlier entrances. Actor skills and individual change durations are outside the model.

## Records

Deploy contract.py without constructor arguments. Each sender can write once per case-sensitive ASCII alphanumeric ref (1–32 characters). Read `get(owner, ref)` with the sender's address (case-insensitive). Missing records return an empty string. Successful records contain input, consensus rows and result as JSON. Use a fresh ref for a revision. Payloads are limited to 4096 characters and each note to 180.

All inputs are public. Validators compare independent model interpretations of supplied text. Shared errors or hostile instructions can still produce incorrect rows. Inspect the stored rows before relying on the calculation. Disagreement can prevent a successful write.

Run `python3 test.py` with the standard library. The mock supplies model responses and exercises disagreement, malformed data and sender isolation. An exhaustive oracle checks assignments and minimality for 64 four-role graphs at four gap settings.

## Network history

Two earlier deployment attempts on Stable Studionet (61999) using genlayer-js 1.1.8 reverted at the EVM consensus entry point. Neither produced a verified deployment. The current source normalizes owner keys to lowercase.

- 0xab678b30c8095c715e268a9d9803ef845c4b1b4c6042f32740532a2b4fa1d85e
- 0xe7f45713ee3f46d938d006c85e416a0de05cb7ac7977f817e4b988568f65fe6a

## Stable Studionet (61999)

[Contract 0x800d124f45A7dc2A7D895C93A40926fF9fdfa46D](https://explorer-studio.genlayer.com/address/0x800d124f45A7dc2A7D895C93A40926fF9fdfa46D) · [Deployment](https://explorer-studio.genlayer.com/tx/0x54423b04933d876f9105d410086c54c5c5c0bea6f26e87ddf10821b538b90d5e) · [Example write](https://explorer-studio.genlayer.com/tx/0x824e1bcb23a7e389115acc293f6a4005f7945033e48dce3c152865b0c2b73b93)

Both transactions finalized with SUCCESS and MAJORITY_AGREE. The [network record](network.json) includes individual votes, the SHA-256 digest of the deployed source and the decoded response. Idle entries do not count as agreement.

To reproduce the read in Studio, call `get("0x974dEb123b5Dd049eA01DC97a1B121283E009654", "demo1")`. Compare the parsed JSON with `readback.decoded`. This is a public example. Use a different sender or a fresh reference to run another case.
