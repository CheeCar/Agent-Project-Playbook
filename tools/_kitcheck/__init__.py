"""Parts the check tools in this folder share.

Internal: not an interface of its own. The tools load it from the folder they are in and from no other copy, so copy
the whole tools folder. Each tool loads every module named in MODULES and its own body (named in BODIES: what each
tool does when it runs), and looks that the other bodies are there and whole; every file here (this one too) ends with
the line WHOLE = True, so that a file cut off, or a folder copied only in part, is told before anything is checked.
"""
MODULES = ("files", "result", "privacy", "sheet", "wordscan", "manifest", "runtime", "scan", "packed", "second", "madeup", "tables")
BODIES = ("self_check_body", "check_en_body", "build_kit_body", "compare_md_docx_body")
WHOLE = True
