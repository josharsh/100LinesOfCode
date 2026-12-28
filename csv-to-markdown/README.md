# CSV to Markdown Table Converter

A small Python command-line utility that converts a CSV file into a Markdown table using only the standard library.

## Usage

```bash
python csv_to_markdown.py data.csv
```

Example input (`data.csv`):

```csv
name,role,notes
Alice,Engineer,"Uses Python | Go"
Bob,Designer,"Line one
Line two"
```

Output:

```markdown
| name | role | notes |
| --- | --- | --- |
| Alice | Engineer | Uses Python \| Go |
| Bob | Designer | Line one<br>Line two |
```

The input file is only read, never modified. Pipes and line breaks inside cells are escaped so the generated table remains valid Markdown.
