# PDF Skill

A skill for reading and extracting content from PDF files.

## Usage

```
/pdf <path_to_pdf_file>
```

## Capabilities

This skill enables:
1. Reading PDF files and extracting text content
2. Extracting tasks, requirements, or structured information from PDFs
3. Processing multi-page PDF documents
4. Handling PDF files for code generation tasks

## Implementation

When the user invokes `/pdf`:

1. Read the PDF file using the Read tool (which supports PDF files natively)
2. Extract and present the content in a structured format
3. If the PDF contains tasks or requirements, parse and present them clearly
4. Offer to help complete any tasks found in the PDF

## Dependencies

- The Read tool natively supports PDF file reading
- For PDFs with more than 10 pages, specific page ranges should be used

## Example

```
User: /pdf document.pdf
Assistant: [Reads PDF and extracts content, presenting tasks clearly]
```