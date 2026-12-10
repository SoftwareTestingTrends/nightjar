#!/bin/zsh
# $TRUSTED is a folder Claude Code already trusts (copies inside it inherit the trust); $REC is where results go.
# The kit's run.sh (nightjar-qa 1.1.0, team commit eb4c407), changed only so the copy is a trusted
# folder (.tmp-trust-l17-reg-...), with its own TMPDIR, and the placeholder author.
W=$TRUSTED/.tmp-trust-l17-team/work; K=$W/skill-tests/triage-bug
E=$1; CFG=$2; N=$3; OUT=$REC/regression
MODEL=claude-sonnet-5-5
NAME=$(python3 -c "import json;print([x for x in json.load(open('$K/evals.json'))['evals'] if x['id']==$E][0]['name'])")
R=$OUT/eval-$E-$NAME/$CFG/run-$N; C=$TRUSTED/.tmp-trust-l17-reg-$E-$CFG-$N
rm -rf $R $C; mkdir -p $R $C && git -C $W archive HEAD | tar -x -C $C
rm -rf $C/skill-tests $C/course-material
[[ $CFG == without_skill ]] && rm -rf $C/plugins/nightjar-qa/skills/triage-bug $C/plugins/nightjar-qa/skills/test-nightjar
cd $C && git init -q && git add -A && git -c user.email=you@example.com -c user.name="NightJar team" commit -qm base && uv sync -q
mkdir -p $C/.tmp; export TMPDIR=$C/.tmp
PROMPT=$(python3 -c "
import json;d=json.load(open('$K/evals.json'));e=[x for x in d['evals'] if x['id']==$E][0]
p=e['prompt']+' '+d['deliverable']
print(('/nightjar-qa:triage-bug '+p) if '$CFG'=='with_skill' else p)")
echo "$PROMPT" > $R/prompt.txt
perl -e 'alarm 900; exec @ARGV' claude -p "$PROMPT" --model $MODEL --setting-sources project --strict-mcp-config --plugin-dir $C/plugins/nightjar-qa \
  --allowedTools "Read,Write,Edit,Glob,Grep,Skill,Bash(python3:*),Bash(uv run:*),Bash(ls:*),Bash(mkdir:*),Bash(make:*),Bash(git status)" \
  --output-format stream-json --verbose < /dev/null > $R/transcript.jsonl 2>$R/stderr.txt
python3 $K/grade.py $K/evals.json $E $C $R
python3 $K/run_info.py $R "$MODEL" "$(claude --version)" "$(git -C $W rev-parse --short HEAD)" \
  "$(git -C $W rev-parse --short HEAD:plugins/nightjar-qa/skills/triage-bug)"
mkdir -p $R/outputs && [[ -d $C/bugs ]] && cp -r $C/bugs $R/outputs/
cd $TRUSTED && rm -rf $C
