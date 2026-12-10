#!/bin/zsh
# $TRUSTED is a folder Claude Code already trusts (copies inside it inherit the trust); $REC is where results go.
# usage: run_team.sh <name> "<prompt>" [noinstall] -- [extra claude args]
# One teammate session: a trusted copy of the teammate's clone at .tmp-trust-l17-<name>,
# plugin installed in the copy (local scope is per clone), sandbox plugin store, own TMPDIR.
T=$TRUSTED/.tmp-trust-l17-team
R=$REC
name=$1 prompt=$2 mode=$3; shift 3; [[ "$1" == "--" ]] && shift
C=$TRUSTED/.tmp-trust-l17-$name; rm -rf $C; cp -R $T/teammate/nightjar $C
O=$R/runs/$name; rm -rf $O; mkdir -p $O $C/.tmp; echo "$prompt" > $O/prompt.txt
export CLAUDE_CODE_PLUGIN_CACHE_DIR=$T/plugin-store TMPDIR=$C/.tmp
[[ -n "$BUNDLE" ]] && cp -R $BUNDLE $C/bugs
cd $C
[[ "$mode" != noinstall ]] && claude plugin install nightjar-qa@nightjar-tools --scope local > $O/install.txt 2>&1
tools="Read,Write,Edit,Glob,Grep,Skill,Bash(python3:*),Bash(make:*),Bash(uv run:*),Bash(ls:*),Bash(mkdir:*),Bash(git status),Bash(git diff:*)"
perl -e 'alarm 900; exec @ARGV' claude -p "$prompt" --model claude-sonnet-5-5 --setting-sources project,local --strict-mcp-config \
  --allowedTools "$tools" "$@" --output-format stream-json --verbose < /dev/null > $O/transcript.jsonl 2> $O/stderr.txt
for d in bugs bug-drafts; do [[ -d $C/$d ]] && cp -R $C/$d $O/; done
git -C $C status --short > $O/status.txt
echo "done $name"
