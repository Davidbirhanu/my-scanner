The Python script `scanner.py` and a sample `urls.txt` have been created in your current directory.

To run the script:

1.  **Ensure `requests` library is installed:**
    If you encounter a `ModuleNotFoundError`, install it using:
    ```bash
    pip3 install requests
    ```

2.  **Execute the script:**
    ```bash
    python3 scanner.py urls.txt
    ```

The script will read URLs from `urls.txt`, check for the 'Content-Security-Policy' header, and print whether it's 'Present' or 'Missing' for each URL. It also handles potential network errors.

You can modify `urls.txt` to include the URLs you wish to check.
