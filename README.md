# Port Scanner

## Overview

This project is a Python-based port scanner that checks common network ports on a target host and identifies which services are accessible.

The scanner attempts to connect to selected ports and generates a scan report containing all detected open ports.

## Features

* Scans a target IP address or hostname
* Checks multiple common ports automatically
* Detects open and closed ports
* Identifies common network services
* Uses socket-based network connections
* Generates a scan report file
* Displays scan results in the terminal

## Ports Scanned

| Port | Service |
| ---- | ------- |
| 21   | FTP     |
| 22   | SSH     |
| 53   | DNS     |
| 80   | HTTP    |
| 443  | HTTPS   |

## Example

Input:

```
Target: google.com
```

Output:

```
Scanning google.com...

Port 21 (FTP) is Closed
Port 22 (SSH) is Closed
Port 53 (DNS) is Open
Port 80 (HTTP) is Open
Port 443 (HTTPS) is Open
```

Generated Report:

```
Port Scan Report
================

Target: google.com

Open Ports Found:

53 - DNS
80 - HTTP
443 - HTTPS
```

## Technologies Used

* Python
* Socket Programming
* Dictionaries
* Lists
* Loops
* Exception Handling
* File Handling

## Project Purpose

This project was created to learn the fundamentals of network scanning and socket programming using Python.

It demonstrates how network services can be discovered by checking whether specific ports are open on a target system.

## Skills Demonstrated

* Network Programming
* Socket Communication
* Port Scanning
* Python Automation
* Error Handling
* Report Generation
* Cybersecurity Fundamentals

