# Prompt 16: Review capture

- Date sent: 23 Dec 2026
- Model / effort: 6 Luna / MEDIUM

## Prompt: Review
~~~text
FOR THIS TASK: I am using model 6 Luna at effort MEDIUM.
Review task. Report only. Do not edit any file and do not commit.
Review the whole repository. Focus on, in this order:
1. Security of uploads: size and type limits, decompression bombs, path or filename
   handling, content-length handling, temporary files.
2. Prompt injection: text inside an uploaded image trying to change the model's output
   or the page. Check that every model-provided string is escaped when rendered.
3. Secrets and logging: anything that could log or store the API key, response content
   or image data.
4. Accessibility of every page the app can produce, including error pages.
5. Error paths: every failure should end in a calm page with the right status code.
6. Dependency or configuration problems, including pinned versions.
For each finding give: severity (blocker, important or minor), file and line, what is
wrong, a concrete failure scenario and a suggested fix. Say clearly if you checked an
area and found nothing. Do not invent findings.
~~~

## Output of prompt
~~~text
Findings
1. Important — Prompt injection is addressed only by prompt wording
   [app/providers/prompts.py (line 164)](dashboard_reader/app/providers/prompts.py:164)
   The extraction prompt says image text is data, never instructions, but the image and prompt are still sent together to the model. A screenshot containing instructions to fabricate values or alter warnings could influence the model’s response. Keep the instruction, and treat extracted content as untrusted throughout: validate it, render strings as escaped text, and avoid letting model output control page structure or behavior.
   Rendering check: I found HTML escaping for model-provided text, titles, labels, values, warnings, IDs, and summary content in [app/rendering/dashboard_page.py](dashboard_reader/app/rendering/dashboard_page.py). I found no model-generated HTML or executable content being inserted.
2. Important — The fixture recorder can persist responses for arbitrary images
   [scripts/record_fixture.py (line 25)](dashboard_reader/scripts/record_fixture.py:25), [scripts/record_fixture.py (line 44)](dashboard_reader/scripts/record_fixture.py:44)
   The script accepts any image path and writes the model response into the configured fixtures directory. If someone records a personal or confidential dashboard, its extracted content can be stored in the repository and later committed. Restrict capture to approved synthetic benchmark images, or require an explicit destination outside the repository and make the privacy implications clear.
3. Minor — Framework-generated failures may not use the app’s calm error page
   [app/main.py (line 72)](dashboard_reader/app/main.py:72), [app/main.py (line 84)](dashboard_reader/app/main.py:84)
   The app maps request validation and expected analysis failures to HTML pages, but only RequestValidationError is explicitly handled. For example, malformed multipart input or an unsupported method can produce FastAPI/Starlette’s default error response instead. Add handlers for the relevant HTTP and multipart parsing errors and return the existing accessible error page with the appropriate status.

Areas checked with no finding
- Upload validation: The route reads in bounded chunks and enforces the configured byte limit; validation checks extension, declared MIME type, file signature, decoded format, and pixel count before loading image pixels. The upload filename is used only for suffix validation, not as a filesystem path. The framework may spool multipart data to a temporary file, and the route closes the upload.
- Content length: The middleware rejects absent or malformed Content-Length and requests above the file limit plus multipart overhead. The route also enforces the actual uploaded file byte limit.
- Decompression bombs: The validator checks dimensions against the configured pixel cap before decoding pixel data and handles Pillow’s decompression-bomb error.
- Secrets and application logging: The API key is read by the SDK and is not logged by application code. Provider logs include status, error class, elapsed time, and token counts, not image bytes or response text. Route errors log only status and a fixed error kind.
- Accessibility: The generated upload, dashboard, and app error pages include a language, title, main landmark, heading structure, skip link, and semantic controls or tables. The error message uses role="alert". This was a source review; I did not run an accessibility audit.
- Dependencies/configuration: pyproject.toml pins the declared runtime and development dependencies, and settings validate upload limits and runtime options. I did not verify package availability from an external index.
~~~
