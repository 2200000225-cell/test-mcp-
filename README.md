# 🧮 MCP Python Client Example

This repository contains a complete example of a **Model Context Protocol (MCP)** client implemented in **Python**.  
The client demonstrates how to connect to an MCP server using the **stdio transport**, list available tools and resources, and perform calculator operations.

---

## 🚀 Overview

This project is based on the [Microsoft MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) tutorial.  
It shows how an MCP client can communicate with an MCP server to perform operations such as addition, subtraction, multiplication, and division.

### Key Features

- Connects to an MCP server via stdio transport  
- Lists all available tools and resources  
- Calls calculator tools (add, subtract, multiply, divide)  
- Reads available resources from the server  
- Handles errors and displays results in a clear format

---

## 🗂️ Project Structure


---

## ⚙️ Requirements

Before running, ensure you have the following installed:

- **Python 3.10+**
- **pip** (Python package manager)
- The `mcp` and `anyio` libraries

You can install all dependencies using:

```bash
pip install mcp anyio
