# SSHUP

A Simple SSH Manager

## Usage & Flags:
```
Usage:
  sshup             Start the interactive menu
  sshup --edit      Open the config file in your default editor
  sshup --list      List configured servers
  sshup --cmd       Run a command on the host
  sshup --version   Get sshup version number
  sshup --help      Show this help message

Flags:
  -e, --edit    Edit the config file
  -l, --list    List all servers
  -c, --cmd     Run command on host
  -v, --version Show version number
  -h, --help    Show this help message
```

## Setup

```
sudo pip3 install . --break-system-packages
```

First run will create a default config file in the below path, make sure to edit with the correct credentials:
```
~/.sshup/config.yaml
```

Launch App:

```
sshup
```

Edit Config:
```
sshup --edit
```
or
```
sshup -e
```
