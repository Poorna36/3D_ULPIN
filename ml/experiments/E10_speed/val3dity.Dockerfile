# val3dity 2.7.0 (GPL-3.0), the validator for 3D solids of the 3D geoinformation group at TU Delft.
# Only used as an outside check of our exports; nothing of it is part of this project.
#   docker build -t val3dity:2.7.0 -f ml/experiments/E10_speed/val3dity.Dockerfile ml/experiments/E10_speed
FROM debian:trixie-slim AS build
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl cmake g++ make libcgal-dev \
       libgeos-dev libgeos++-dev libeigen3-dev libboost-filesystem-dev \
    && curl -sL https://github.com/tudelft3d/val3dity/archive/refs/tags/2.7.0.tar.gz | tar xz \
    && cmake -S val3dity-2.7.0 -B out -DCMAKE_BUILD_TYPE=Release && cmake --build out -j4 \
    && mkdir /libs && ldd out/val3dity | awk '/=> \//{print $3}' | grep -vE "/(libc|libm|libpthread|ld-linux)" | xargs -I{} cp {} /libs
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends libmpfr6 && rm -rf /var/lib/apt/lists/*
COPY --from=build /out/val3dity /usr/local/bin/val3dity
COPY --from=build /libs /opt/libs
ENV LD_LIBRARY_PATH=/opt/libs
USER nobody
ENTRYPOINT ["val3dity"]
