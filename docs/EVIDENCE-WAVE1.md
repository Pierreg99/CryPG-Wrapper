# Evidence: baseline PR #1
Source: commit 2fae259f66f1f0f72b132c7036c1d038fb28b389; GitHub run [49400833062](https://github.com/Pierreg99/CryPG-Wrapper/actions/runs/49400833062).
Observed Ubuntu job 152049861746: 5 core tests and 1 CLI integration test passed; cargo build, benchmark (100000 iterations, checksum 5000050000), C/C++ smoke and Python smoke (1 test) succeeded; roadmap check 100 unique IDs. Windows job 152049862518 succeeded. macOS queued when inspected. Main push run 49401197226: Ubuntu and Windows successful, macOS queued when inspected.
Phase IDs 011–019, 021–023, 041–045, 051–053, 061–066 verified **for baseline commit only** by Linux job/test log. 001–009, 067, 091–092 remain artifact-only pending content/UX acceptance; 010 remains partial until the matrix finishes. New commit requires regression CI; no independent release review claimed.
PR #1 was merged before wave 2; wave 2 uses new branch. No merge performed by this wave.
