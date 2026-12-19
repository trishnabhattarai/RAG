## Project Architecture

[![View Interactive Architecture](https://github.com/trishnabhattarai/RAG/blob/main/image/Screenshot%202026-12-10%20115106.png)](https://trishnabhattarai.github.io/RAG/)

**Click the preview above to explore the interactive RAG architecture diagram.**

## Debugging
### PDF Text Extraction

During the development of this RAG-based chatbot, I encountered an issue where the PDF text extraction function returned only the content from the last page instead of extracting the complete document.
![PDF Extraction Testing](https://github.com/trishnabhattarai/RAG/blob/main/image/Screenshot%202026-12-19%20151015.png)

### 1. Identifying the Problem

The initial implementation assigned the extracted text to the same variable during every loop iteration. This overwrote the previously extracted page content, so only the final page was returned.

### 2. Debugging and Testing

To identify the root cause, I tested the PDF extraction process independently and inspected the extracted text page by page. This helped confirm that the PDF contained the required information and that the extraction process could retrieve content from both pages.

### 3. Implementing the Fix

I introduced an accumulator variable (`extracted_text`) to combine the content of every page instead of overwriting it.

```python
import pymupdf

def extract_text_from_pdf(file_path):

    document = pymupdf.open(file_path)

    extracted_text = ""

    for page in document:

        text_of_each_page = page.get_text("text")

        extracted_text += text_of_each_page + "\n"

    document.close()

    return extracted_text
```

### 4. Result and Key Learning

The updated implementation successfully extracts and combines text from all PDF pages.

This debugging experience helped me understand the importance of variable assignment, loop execution, and data accumulation in Python. It also highlighted how an issue in the initial document ingestion stage can affect the entire RAG pipeline, including text chunking, embedding generation, retrieval, and final LLM responses.

![Identifying the Extraction Issue](https://github.com/trishnabhattarai/RAG/blob/main/image/Screenshot%202026-12-19%20151717.png)

![Verifying the Extraction Output](https://github.com/trishnabhattarai/RAG/blob/main/image/Screenshot%202026-12-19%20155050.png)

---

