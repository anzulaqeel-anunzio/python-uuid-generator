# UUID Generator

A simple command-line tool to generate one or more UUIDs (Universally Unique Identifiers).

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Version Support**: Generates UUID v4 (random) and v1 (time-based).
*   **Batch Generation**: Create multiple IDs in a single command.
*   **Zero Dependencies**: Uses Python's built-in `uuid` module.

## Usage

```bash
python run_generator.py [options]
```

### Options

*   `--version`, `-v`: UUID version (1 or 4). Default is 4.
*   `--count`, `-c`: Number of UUIDs to generate. Default is 1.
*   `--output`, `-o`: Save to file.

### Examples

**1. Generate Single UUID**
```bash
python run_generator.py
# Output: f47ac10b-58cc-4372-a567-0e02b2c3d479
```

**2. Generate Bulk**
```bash
python run_generator.py -c 10 -o ids.txt
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
