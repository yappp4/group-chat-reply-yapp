# group-chat-reply-yapp

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/yappp4/group-chat-reply-yapp/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/yappp4/group-chat-reply-yapp/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

A make.fun entry for "The One Reply That Ends Any Group-Chat Argument".
The program writes a single reply to `/output/entry.txt`:

> 47 messages, 3 deleted, 0 decisions: we invented a meeting with worse
> chairs. Screenshot this before someone types 'as I said'.

The line runs 21 words and 127 characters, inside the brief's 25-word cap
and the 280-character gate. `main.py` checks both caps before writing,
resolves its output directory from `MAKEFUN_OUTPUT_DIR` (falling back to
`/output`, then a folder beside the script), and needs no dependencies
beyond Python 3.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
