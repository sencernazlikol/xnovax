# Dolphy-py

A modular, Python-based multi-tool application designed for Android. Built with Kivy and packaged using Buildozer, this project focuses on network analysis and utility tools within a unified interface.

## Architecture and Modules

The application is structured into independent modules:
- **Network Analysis:** Utilizes multithreading to scan local subnet ranges and identify open ports (80, 443, 22, 8080).
- **QR Code Utility:** A dynamic generator that creates and exports QR codes locally.
- **Bluetooth and NFC Interfaces:** Standardized UI skeletons prepared for future hardware-level integration via Pyjnius.

## Build Pipeline

This repository includes a continuous integration and delivery (CI/CD) pipeline using GitHub Actions. Any code pushed to the `main` branch automatically triggers a build process on a Linux runner, compiling the Kivy application into a deployable Android Package (APK) artifact.

## License

This project is proprietary. All rights reserved.

## Author

Developed and maintained by **Xcodepy**.
