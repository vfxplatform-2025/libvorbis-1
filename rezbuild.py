# -*- coding: utf-8 -*-

import os
import sys
import shutil
import subprocess
import importlib.util

def run(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, check=True, cwd=cwd)

def clean(path):
    if os.path.exists(path):
        print(f"[CLEAN] Removing {path}")
        shutil.rmtree(path)

def get_package_info():
    pkg_path = os.path.join(os.path.dirname(__file__), "package.py")
    spec = importlib.util.spec_from_file_location("package", pkg_path)
    pkg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pkg)
    name = getattr(pkg, "name", "unknown")
    version = getattr(pkg, "version", "unknown")
    return name, version

def resolve_archive_name(libname, version):
    archive_map = {
        "libopus": f"opus-{version}.tar.gz",
        "libvorbis": f"libvorbis-{version}.tar.gz",
        "lame": f"lame-{version}.tar.gz"
    }
    extract_map = {
        "libopus": f"opus-{version}",
        "libvorbis": f"libvorbis-{version}",
        "lame": f"lame-{version}"
    }
    return archive_map[libname], extract_map[libname]

def build(source_path, build_path, targets):
    name, version = get_package_info()
    install_path = f"/core/Linux/APPZ/packages/{name}/{version}"

    tarball, src_dir = resolve_archive_name(name, version)
    tar_path = os.path.join(source_path, "source", tarball)
    extract_path = os.path.join(source_path, "source", src_dir)

    if not os.path.exists(tar_path):
        print(f"❌ Source tarball not found: {tar_path}")
        sys.exit(1)

    clean(extract_path)
    if "install" in targets:
        clean(install_path)

    run(f"tar -xvf {tarball}", cwd=os.path.join(source_path, "source"))

    os.chdir(extract_path)
    run(f"./configure --prefix={install_path} --enable-shared --disable-static")
    run("make -j$(nproc)")

    if "install" in targets:
        run("make install")

        # 📄 package.py 복사
        pkg_src = os.path.join(source_path, "package.py")
        pkg_dst = os.path.join(install_path, "package.py")
        if os.path.exists(pkg_src):
            print(f"📄 Copying package.py → {pkg_dst}")
            shutil.copy(pkg_src, pkg_dst)

    print(f"✅ {name} build complete.")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        targets=sys.argv[1:]
    )
