# TP07 - Hadoop MapReduce

This solution includes WordCount, campus check-in counts, event type counts, late check-ins, reducer/combiner experiments, a scale-data generator, and report answers.

## Files
- data/: supplied small input datasets.
- src/: Python mappers, reducers and generator.
- output/: local copies of job output.
- screenshots/: requested evidence from HDFS/YARN.
- report.md: answers and measurement fields.

## Environment
Run in Linux, WSL2 or the university Hadoop host with Hadoop 3.x, HDFS/YARN running, compatible Java and Python 3.8+. Scripts use only Python's standard library. Do not format an existing NameNode.

Check the setup and find the Streaming JAR:
    hadoop version
    java -version
    python3 --version
    hdfs dfs -ls /
    yarn node -list
    find "$HADOOP_HOME" -name 'hadoop-streaming*.jar'
    export STREAMING_JAR="/actual/path/to/hadoop-streaming-3.x.x.jar"

From this directory, upload inputs:
    export HDFS_TP="/user/$USER/tp07"
    hdfs dfs -mkdir -p "$HDFS_TP/input"
    hdfs dfs -put -f data/wordcount.txt "$HDFS_TP/input/"
    hdfs dfs -put -f data/campus_events.csv "$HDFS_TP/input/"

## WordCount
    mkdir -p output
    hadoop jar "$STREAMING_JAR" \
      -files src/wc_mapper.py,src/wc_reducer.py \
      -mapper "python3 wc_mapper.py" -reducer "python3 wc_reducer.py" \
      -input "$HDFS_TP/input/wordcount.txt" -output "$HDFS_TP/wordcount-output"
    hdfs dfs -cat "$HDFS_TP/wordcount-output/part-*" | tee output/wordcount.txt

Hadoop requires a new output path on each run. Remove only the previous job output or choose another name.

## Campus jobs
Department check-in counts:
    hadoop jar "$STREAMING_JAR" -files src/campus_mapper.py,src/campus_reducer.py \
      -mapper "python3 campus_mapper.py" -reducer "python3 campus_reducer.py" \
      -input "$HDFS_TP/input/campus_events.csv" -output "$HDFS_TP/department-counts"
    hdfs dfs -cat "$HDFS_TP/department-counts/part-*" | tee output/department-counts.txt

For event types, replace campus_mapper.py with campus_event_type_mapper.py and use output path "$HDFS_TP/event-type-counts".

Late check-ins (strictly after 08:15 UTC):
    hadoop jar "$STREAMING_JAR" -files src/late_checkin_mapper.py,src/identity_reducer.py \
      -mapper "python3 late_checkin_mapper.py" -reducer "python3 identity_reducer.py" \
      -input "$HDFS_TP/input/campus_events.csv" -output "$HDFS_TP/late-checkins"

Expected from the CSV: Computer Science 3, Mathematics 3, Physics 3; event types check-in 9, open-course 2, library-entry 1. The handout says Mathematics 2, but CSV rows 2, 6 and 12 are valid check-ins, so its expected count conflicts with the data. Late rows are S204 at 08:20, 08:30 and 08:40, plus S411 at 08:22. For a map-only run set -D mapreduce.job.reduces=0 and omit -reducer.

## Experiments
Use a fresh output path and set -D mapreduce.job.reduces=2 to compare reducer counts. For the combiner run, add -combiner "python3 campus_reducer.py". Sum is associative and commutative, so the same reducer is safe as a combiner; Hadoop may invoke it zero, one or multiple times.

Generate and upload 10,000 synthetic rows:
    python3 src/generate_synthetic.py 10000
    hdfs dfs -mkdir -p "$HDFS_TP/scale-input"
    hdfs dfs -put -f data/campus_events_large.csv "$HDFS_TP/scale-input/"

Record input bytes, map/reduce task counts, elapsed time and counters from YARN. One small run is not proof of a speedup.

## Evidence and submission
Save screenshots in screenshots/: HDFS input and contents, WordCount, department counts, late check-ins, YARN status, and two optimization experiments. Fill actual measurements in report.md. Do not submit logs, credentials, temporary files, virtual environments or large generated outputs. Retrieve outputs with hdfs dfs -get HDFS_OUTPUT_PATH output/. Inspect jobs with yarn application -list and yarn application -status APPLICATION_ID. Cleanup only after saving evidence: hdfs dfs -rm -r "$HDFS_TP".
