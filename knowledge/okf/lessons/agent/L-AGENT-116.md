---
type: "IDMC Lesson"
title: "On-agent address verification lives inside Data_Integration_Server: .MD6 reference files under data/avdata, a licence file fetched at each start, and the engine settings printed in the job log"
description: "There is no separate address-verification engine in `agentEngines`: CDQ and AV run inside Data_Integration_Server."
tags: ["agent", "fact", "540"]
x-idmc-id: "L-AGENT-116"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# On-agent address verification lives inside Data_Integration_Server: .MD6 reference files under data/avdata, a licence file fetched at each start, and the engine settings printed in the job log

There is no separate address-verification engine in `agentEngines`: CDQ and AV run inside Data_Integration_Server. The USA reference data sits in `<agent_home>/apps/Data_Integration_Server/data/avdata/FileSetA/`: `USA_ADV_VRF_BIA_*` (verification, about 1.66 GB), `USA_ADV_ENR_GRT_*` (rooftop geocoding, about 786 MB), `_GAP_*` (arrival point, about 705 MB), `_GST_*` (standard geocoding, about 540 MB) and `_EN1_*` (enrichment, about 399 MB), about 4.1 GB in all and no CASS files ([L-DQ-125](../dq-profiling/L-DQ-125.md)). The files end in `.MD6`, so a search for `*.MD` misses them. The licence file `data/avLicenseFile/AV_IDMC_IPU.LIC` is downloaded again at every AddressValidator start (LicenseID AV_IDMC_IPU), so on-agent AV is IPU-metered. The job log prints Engine Version, AV Function Version (6.9.0 seen), NumFunctionServers, MaxMemoryMegabytes and preloading usage; the values seen were 1 function server, 8,192 MB and 0 MB preload, i.e. single-threaded with no preload. `Address verification library error (-12000)` 'Address verification failed due to insufficient memory. Review the preload properties on the runtime configuration ...' means the preload and memory settings ask for more than the DTM or its container can give; -12001 was seen once as a generic library error. Measured throughput per DTM was 160 addresses/s in a pipeline that selected its input with a heavy query and 550-580/s in a key-ordered Cleanse + Verifier mapping ([L-DQ-120](../dq-profiling/L-DQ-120.md)), so measure your own pipeline and scale out with parallel tasks over disjoint key ranges. Raising NumFunctionServers or preload is the documented lever but was not tested here.

# Evidence

Reference-data and licence file listings on two agents of one org; verifier job logs; one -12000 failure in the activity log; per-run timings (2026-11-01)[^evidence]

[^evidence]: Field evidence
