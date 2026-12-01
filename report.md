# TP07 Technical Report

## Results
Fill task counts, runtimes, file sizes and counters from your actual YARN run; they depend on the cluster.

| Job | Input | Maps | Reduces | Runtime | Result |
|---|---:|---:|---:|---:|---|
| WordCount | 185 B; 5 text lines | 2 | 1 | 17.24 s | expected word totals below; 2 map tasks reported |
| Department, one reducer | 668 B; 12 CSV rows | 2 | 1 | 15.95 s | Computer Science 3, Mathematics 3, Physics 3 |
| Department, two reducers | 668 B; 12 CSV rows | 2 | 2 | 15.35 s | same totals; map output 9, reduce input 9, reduce output 3 |
| Department with combiner | 668 B; 12 CSV rows | 2 | 1 | 15.17 s | same totals; combine 9 mapper records to 6, reduce input 6 and output 3 |
| Late check-ins | 668 B; 12 CSV rows | 2 | 1 | 17.28 s | four records after 08:15 UTC |
| Late check-ins, map-only | 668 B; 12 CSV rows | 2 | 0 | 9.59 s | same four records, written directly from mappers |
| Event types | 668 B; 12 CSV rows | 2 | 1 | 15.18 s | check-in 9, open-course 2, library-entry 1 |
| Scale | 10,000 rows (531 KB local; 530.4 KB HDFS) | 2 | 1 | 13.82 s | CS 2,501; Math 2,500; Physics 2,500 |

The practical's expected Mathematics count (2) conflicts with the CSV: rows 2, 6 and 12 are valid Mathematics check-ins. The mapper follows the instruction to count every valid check-in, giving three departments with three records each.

## WordCount expected output
data 4; hadoop 2; mapreduce 2; and 1; big 1; processing 1; scalable 1; stores 1; in 2; parallel 1; uses 1; mapper 1; reducer 1; tasks 1; locality 1; reduces 1; network 1; transfer 1; makes 1; processes 1; hdfs 1.

## Answers
1. **HDFS, YARN, MapReduce:** HDFS stores distributed file blocks and metadata. YARN allocates resources and schedules containers. MapReduce runs map and reduce tasks in those containers.
2. **Data flow:** Input is in HDFS. InputFormat creates splits and RecordReader supplies records to mappers. Streaming passes text to Python over standard input. Mapper pairs are partitioned, shuffled, sorted and grouped by key. Reducers aggregate and write part files to a new HDFS output directory.
3. **Streaming input and WordCount:** TextInputFormat supplies a byte-offset key and line value, represented to Streaming as tab-separated text. The mapper ignores the offset and emits (lowercase_word, 1).
4. **Shuffle and Sort:** Hadoop transfers mapper output to reducers, sorts by key and groups values. All values for a key must reach the same reducer for a complete aggregate.
5. **Partitioner:** It selects the reducer for each key. Splitting one key across reducers causes incomplete or duplicated aggregates.
6. **Combiner:** It can aggregate mapper-local values to reduce network traffic. Sum is associative and commutative and is safe. Average-of-averages is not; carry sum and count. A combiner is optional and may run zero or multiple times.
7. **Reducer comparison:** The two-reducer run used 2 maps and 2 reducers, wrote two part files, and preserved totals. It had 9 map output records and 9 reduce input records, with 3 output groups. The combiner run used 2 maps and 1 reducer; the combiner reduced 9 mapper records to 6 records before reduce, with totals unchanged. Map-only writes mapper output without reducer grouping.
8. **Existing output:** Hadoop requires a new output path to avoid accidental overwrite or mixing with prior results.
9. **Splits and mappers:** Normally a map task handles one input split, not necessarily one whole file. Format, compression and split sizing affect the number.
10. **TP06 and TP07:** TP06 reads ongoing Kafka events, applies streaming DataFrame/window logic and checkpoints, targeting low latency. TP07 reads bounded HDFS files and runs batch MapReduce, suited to historical aggregation.
11. **Use cases:** Use streaming for continuous campus alerts because it can react to arriving events. Use MapReduce for nightly processing of large historical files. This is workload-based, not a benchmark claim.
12. **Issues encountered:** (1) Hadoop could not create logs under /opt/hadoop because the install folder was not writable. Evidence: “Permission denied” creating /opt/hadoop/logs. Fix: set HADOOP_LOG_DIR to /home/dell/hadoop-logs. (2) The first Streaming submission failed with NoClassDefFoundError for JobConf after HADOOP_MAPRED_HOME was set to the share/hadoop/mapreduce subfolder. Fix: set it to the Hadoop root (/opt/hadoop), restart YARN, then the jobs succeeded.

## Fill after running
- Hadoop, Java and Python versions: Hadoop 3.5.0; Java 17.0.21.1; Python 3.14.4.
- Input size and HDFS block size: scale CSV 531 KB locally / 530.4 KB in HDFS; block size: 134,217,728 bytes (128 MiB).
- YARN application IDs, durations, map/reduce counts: application IDs application_1796159560285_0001 through _0008; all succeeded. Per-run durations and map/reduce counts are in the table.
- Part-file counts and counters: scale output has 1 reducer part; map input 10,001 records (including header), map output 7,501, reduce input 7,501, reduce output 3.
- Optimization observations: two reducers produced two part files with unchanged totals. Combiner reduced records entering reduce from 9 to 6 (33% fewer) and preserved totals; it was optional and applied on these maps.
- Two actual issues, evidence and fixes:
- Screenshot filenames: combiner.png, department-counts.png, event-type-counts.png, hdfs-input.png, job-summary1.png, job-summary2.png, late-checkins.png, optimization-counters.png, scale-counters.png, scale-run.png, two-reducers.png, wordcount.png, yarn-status.png.
