# package.py
# -*- coding: utf-8 -*-
name        = "libvorbis"
version     = "1.3.7"
authors     = ["M83"]
description = "Vorbis audio codec for FFmpeg/Qt"

build_requires = [
    "gcc-11.5.0",
]

build_command = "python {root}/rezbuild.py install"

def commands():
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib")
    env.PKG_CONFIG_PATH.prepend("{root}/lib/pkgconfig")

