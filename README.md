# Internal Knowledge Assistant

An internal assistant with an access check. A document the role cannot see is invisible, even when its words match better.

Answer a staff question only from documents that role is allowed to read, and cite the source.

## Features

- The role must be on the document.
- At least two shared words are required.
- The source id is returned with the answer.
- A hidden document cannot win.

## Quick start

```bash
python internal_knowledge_assistant.py
python test_internal_knowledge_assistant.py
```

## Example

```python
from internal_knowledge_assistant import ask
print(ask('What is the refund window?', [{'id':'a','roles':['staff'],'text':'The refund window is 30 days.'}], 'staff')['sources'])
```

## How it fits together

Documents are filtered by role before scoring. The score is shared words. Fewer than two shared words returns no answer rather than a near miss.

## Limits

This does not connect to a drive or a wiki. Pass the documents the role is allowed to see, or pass all documents with their role lists.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
