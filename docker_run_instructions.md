The Docker container for your security scanner is now fully functional.

You can run it using the command:
```bash
docker run --rm security-scanner
```

This command will execute the `scanner.py` script inside the container, using the `urls.txt` file located in the `/app` directory of the container (which is copied from your local `urls.txt` during the build process). It will then output the Content-Security-Policy header status for each URL.