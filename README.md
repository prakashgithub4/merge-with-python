# Assignment 1: PDF Merger using Python

## Objective

Create a Python program that merges two PDF files into a single new PDF.

## Requirements

1.  Accept two PDF file paths as input.
2.  Check whether both PDF files exist.
3.  Read both PDF files using the `pypdf` library.
4.  Merge all pages from the first PDF followed by all pages from the
    second PDF.
5.  Generate a new PDF named `merged_output.pdf`.
6.  Display a success message after generating the PDF.
7.  Handle errors gracefully (invalid PDF, missing file, etc.).

## Expected Result

-   **Input:** `document1.pdf` (3 pages)
-   **Input:** `document2.pdf` (5 pages)
-   **Output:** `merged_output.pdf` (8 pages)

## Rules

-   Use only the `pypdf` library for PDF operations.
-   Do not use external PDF-merging tools.
-   Organize your program using functions.
-   Do not write everything inside a single function.

## Bonus Challenge

Allow the user to merge more than two PDF files.

------------------------------------------------------------------------

**Try implementing it yourself first.** Focus on understanding the
functions and the flow.
