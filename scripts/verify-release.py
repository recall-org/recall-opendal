#!/usr/bin/env python3
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tomllib

VERSION = r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-(alpha|beta|rc)\.[1-9][0-9]*)?"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    package = tomllib.loads(Path("Cargo.toml").read_text())["package"]
    require(package["name"] == "recall-opendal", "Unexpected package name")
    require(re.fullmatch(VERSION, package["version"]), "Invalid package version")
    if sys.argv[1] == "tag":
        tag = os.environ["RELEASE_TAG"]
        require(re.fullmatch("v" + VERSION, tag), "Invalid release tag")
        require(tag == "v" + package["version"], "Tag and package versions differ")
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        target = subprocess.check_output(["git", "rev-parse", "--verify", "refs/tags/" + tag + "^{commit}"], text=True).strip()
        require(head == target, "HEAD and release tag commits differ")
        values = {"sha": head, "version": package["version"], "prerelease": str("-" in package["version"]).lower()}
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            for key, value in values.items():
                output.write(f"{key}={value}\n")
        print(json.dumps(values))
    elif sys.argv[1] == "manifest":
        manifest = json.loads(Path(sys.argv[2]).read_text())
        require(manifest.get("name") == "opendal", "Unexpected extension name")
        require(manifest.get("version") == package["version"], "Manifest and package versions differ")
        require(type(manifest.get("protocol")) is int and manifest["protocol"] == 2, "Unexpected CLI protocol")
        require(type(manifest.get("transport_version")) is int and manifest["transport_version"] == 1, "Unexpected transport version")
        require(isinstance(manifest.get("min_recall"), str) and re.fullmatch(VERSION, manifest["min_recall"]), "Invalid minimum Recall version")
        print(json.dumps(manifest, sort_keys=True))
    else:
        raise SystemExit("Use tag or manifest")


if __name__ == "__main__":
    main()
