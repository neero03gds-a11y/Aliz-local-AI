"use client";

import { useEffect, useMemo, useRef, useState, type CSSProperties, type PointerEvent as ReactPointerEvent } from "react";
// @ts-expect-error Local browser-only Three.js runtime is intentionally vendored for the visual prototype.
import * as THREE from "./vendor/three.module.js";

type CoreState = "idle" | "working" | "speaking";
type LaunchPhase = "icon" | "wordmark" | "portal" | "widget" | "complete";
type UiProfile = "Általános" | "Gamer" | "Fejlesztő";

const stateCopy: Record<CoreState, { label: string; detail: string }> = {
  idle: {
    label: "Készenlét",
    detail: "Minden rendszer elérhető",
  },
  working: {
    label: "Folyamatban",
    detail: "A Core feldolgozza az eseményeket",
  },
  speaking: {
    label: "Beszéd",
    detail: "Hangvezérelt vizuális reakció",
  },
};

const navItems = [
  ["Áttekintés", "⌘", "PREVIEW"],
  ["Rendszerkép", "◉", "PREVIEW"],
  ["Monitorok", "▥", "PREVIEW"],
  ["Beszélgetés", "◌", "PREVIEW"],
  ["Aktivitás", "⌁", "PREVIEW"],
  ["Képességek", "✦", "PREVIEW"],
  ["Integrációk", "⌘", "VISION"],
  ["Engedélyek", "◇", "PREVIEW"],
  ["Beállítások", "⚙", "LOCAL"],
] as const;

const surfaceStatus: Record<string, "PREVIEW" | "VISION" | "LOCAL"> = Object.fromEntries(
  navItems.map(([label, , status]) => [label, status]),
) as Record<string, "PREVIEW" | "VISION" | "LOCAL">;

const monitors = [
  ["CPU", "28%", 28, "2,4 GHz · 8 mag"],
  ["Memória", "46%", 46, "7,3 / 16 GB"],
  ["Tárhely", "62%", 62, "620 GB / 1 TB"],
  ["Hálózat", "38%", 38, "↓ 312 · ↑ 285 Mbps"],
] as const;

function LivingCoreVisual({ state }: { state: CoreState }) {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const context = canvas.getContext("2d");
    if (!context) return;
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let frame = 0;
    let start = performance.now();
    let width = 0;
    let height = 0;
    let pixelRatio = 1;

    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      pixelRatio = Math.min(window.devicePixelRatio || 1, 2.5);
      width = Math.max(1, rect.width);
      height = Math.max(1, rect.height);
      canvas.width = Math.round(width * pixelRatio);
      canvas.height = Math.round(height * pixelRatio);
      context.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
    };
    const observer = new ResizeObserver(resize);
    observer.observe(canvas);
    resize();

    const continents: Array<Array<[number, number]>> = [
      [[72, -10], [66, 20], [60, 42], [52, 54], [44, 42], [36, 28], [34, 10], [43, -8], [52, -12], [60, -22]],
      [[35, -17], [37, 4], [31, 18], [20, 32], [6, 43], [-12, 39], [-27, 30], [-35, 18], [-28, 7], [-10, -2], [7, -9], [22, -17]],
      [[72, 42], [68, 82], [58, 120], [48, 145], [34, 138], [22, 112], [8, 104], [5, 82], [22, 70], [30, 50], [42, 38], [55, 30]],
      [[72, -168], [68, -130], [55, -100], [48, -74], [32, -82], [20, -104], [28, -118], [46, -128], [60, -150]],
      [[12, -81], [4, -72], [-12, -66], [-28, -58], [-52, -70], [-40, -76], [-18, -80], [0, -78]],
      [[-11, 113], [-20, 146], [-39, 153], [-44, 132], [-31, 113]],
      [[-12, 43], [-17, 50], [-26, 47], [-24, 43]],
    ];

    const project = (lat: number, lon: number, rotation: number, cx: number, cy: number, radius: number) => {
      const phi = lat * Math.PI / 180;
      const lambda = lon * Math.PI / 180 + rotation;
      const cosPhi = Math.cos(phi);
      return {
        x: cx + Math.sin(lambda) * cosPhi * radius,
        y: cy - Math.sin(phi) * radius * 0.94,
        z: Math.cos(lambda) * cosPhi,
      };
    };

    const drawOrbit = (cx: number, cy: number, radius: number, time: number, front: boolean) => {
      context.save();
      context.translate(cx, cy);
      context.rotate(-0.12);
      context.beginPath();
      const steps = 220;
      let drawing = false;
      for (let index = 0; index <= steps; index += 1) {
        const angle = (index / steps) * Math.PI * 2;
        const isFront = Math.sin(angle) >= 0;
        if (isFront !== front) {
          drawing = false;
          continue;
        }
        const audioWave = state === "speaking" ? Math.sin(angle * 15 - time * 0.014) * radius * 0.026 : 0;
        const x = Math.cos(angle) * (radius * 1.63 + audioWave);
        const y = Math.sin(angle) * (radius * 0.39 + audioWave * 0.3);
        if (!drawing) context.moveTo(x, y);
        else context.lineTo(x, y);
        drawing = true;
      }
      const ring = context.createLinearGradient(-radius * 1.6, 0, radius * 1.6, 0);
      ring.addColorStop(0, front ? "#fff0a0" : "rgba(255,189,60,.16)");
      ring.addColorStop(0.42, front ? "#ffb52f" : "rgba(255,189,60,.26)");
      ring.addColorStop(0.72, front ? "#fff7c7" : "rgba(255,220,120,.22)");
      ring.addColorStop(1, front ? "#e58d10" : "rgba(255,189,60,.12)");
      context.strokeStyle = ring;
      context.lineWidth = front ? 3.6 : 1.4;
      context.shadowColor = "#ffbd3c";
      context.shadowBlur = front ? 22 : 7;
      context.stroke();
      if (front) {
        context.globalAlpha = 0.32;
        context.lineWidth = 8;
        context.stroke();
      }
      context.restore();
    };

    const draw = (now: number) => {
      const elapsed = reducedMotion ? 0 : now - start;
      const speed = state === "idle" ? 0 : state === "speaking" ? 0.000045 : 0.000025;
      const rotation = -0.18 + elapsed * speed;
      context.clearRect(0, 0, width, height);
      const cx = width / 2;
      const cy = height / 2 - 2;
      const radius = Math.min(width, height) * 0.325;
      const accent = getComputedStyle(canvas).getPropertyValue("--ui-accent").trim() || "#2ed7ff";

      const spaceGlow = context.createRadialGradient(cx, cy, radius * 0.35, cx, cy, radius * 2.15);
      spaceGlow.addColorStop(0, "rgba(0,150,210,.13)");
      spaceGlow.addColorStop(0.48, "rgba(0,92,145,.045)");
      spaceGlow.addColorStop(1, "rgba(0,0,0,0)");
      context.fillStyle = spaceGlow;
      context.fillRect(0, 0, width, height);

      for (let index = 0; index < 66; index += 1) {
        const x = (Math.sin(index * 91.73) * 0.5 + 0.5) * width;
        const y = (Math.sin(index * 47.11 + 1.7) * 0.5 + 0.5) * height;
        const pulse = 0.14 + (Math.sin(elapsed * 0.0012 + index) + 1) * 0.12;
        context.fillStyle = index % 9 === 0 ? `rgba(255,214,118,${pulse})` : `rgba(80,215,255,${pulse})`;
        const star = index % 7 === 0 ? 1.4 : 0.65;
        context.fillRect(x, y, star, star);
      }

      drawOrbit(cx, cy, radius, elapsed, false);

      context.save();
      context.beginPath();
      context.arc(cx, cy, radius * 1.045, 0, Math.PI * 2);
      context.strokeStyle = "rgba(52,207,255,.12)";
      context.lineWidth = radius * 0.055;
      context.shadowColor = accent;
      context.shadowBlur = 30;
      context.stroke();
      context.restore();

      context.save();
      context.beginPath();
      context.arc(cx, cy, radius, 0, Math.PI * 2);
      context.clip();

      const ocean = context.createRadialGradient(cx - radius * 0.38, cy - radius * 0.42, radius * 0.02, cx + radius * 0.12, cy + radius * 0.08, radius * 1.18);
      ocean.addColorStop(0, "#28d7f2");
      ocean.addColorStop(0.16, "#078aae");
      ocean.addColorStop(0.46, "#03506f");
      ocean.addColorStop(0.76, "#01283e");
      ocean.addColorStop(1, "#000810");
      context.fillStyle = ocean;
      context.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);

      const oceanTexture = context.createLinearGradient(cx - radius, cy - radius, cx + radius, cy + radius);
      oceanTexture.addColorStop(0, "rgba(255,255,255,.08)");
      oceanTexture.addColorStop(0.4, "rgba(10,130,170,.02)");
      oceanTexture.addColorStop(0.64, "rgba(0,0,0,.12)");
      oceanTexture.addColorStop(1, "rgba(0,0,0,.42)");
      context.fillStyle = oceanTexture;
      context.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);

      context.strokeStyle = "rgba(91,220,255,.16)";
      context.lineWidth = 0.75;
      for (let latitude = -60; latitude <= 60; latitude += 20) {
        context.beginPath();
        let active = false;
        for (let longitude = -180; longitude <= 180; longitude += 4) {
          const point = project(latitude, longitude, rotation, cx, cy, radius);
          if (point.z <= 0) {
            active = false;
            continue;
          }
          if (!active) context.moveTo(point.x, point.y);
          else context.lineTo(point.x, point.y);
          active = true;
        }
        context.stroke();
      }
      for (let longitude = -160; longitude < 180; longitude += 20) {
        context.beginPath();
        let active = false;
        for (let latitude = -88; latitude <= 88; latitude += 3) {
          const point = project(latitude, longitude, rotation, cx, cy, radius);
          if (point.z <= 0) {
            active = false;
            continue;
          }
          if (!active) context.moveTo(point.x, point.y);
          else context.lineTo(point.x, point.y);
          active = true;
        }
        context.stroke();
      }

      continents.forEach((continent, continentIndex) => {
        const points = continent.map(([lat, lon]) => project(lat, lon, rotation, cx, cy, radius));
        const visible = points.filter((point) => point.z > -0.08);
        if (visible.length < 3) return;
        context.beginPath();
        context.moveTo(visible[0].x, visible[0].y);
        visible.forEach((point, index) => {
          const next = visible[(index + 1) % visible.length];
          context.quadraticCurveTo(point.x, point.y, (point.x + next.x) / 2, (point.y + next.y) / 2);
        });
        context.closePath();
        const land = context.createLinearGradient(cx - radius * 0.4, cy - radius * 0.5, cx + radius * 0.5, cy + radius * 0.5);
        land.addColorStop(0, continentIndex % 2 ? "#9fe86c" : "#74f28c");
        land.addColorStop(0.48, "#32c878");
        land.addColorStop(1, "#08705d");
        context.fillStyle = land;
        context.shadowColor = "#4bf59b";
        context.shadowBlur = 11;
        context.fill();
        context.shadowBlur = 0;
        context.strokeStyle = "rgba(196,255,188,.72)";
        context.lineWidth = 0.8;
        context.lineJoin = "round";
        context.stroke();
      });

      for (let index = 0; index < 110; index += 1) {
        const lat = Math.sin(index * 2.71) * 58;
        const lon = ((index * 47.3) % 360) - 180;
        const point = project(lat, lon, rotation, cx, cy, radius);
        if (point.z < 0.18 || index % 3 === 0) continue;
        context.fillStyle = index % 8 === 0 ? "rgba(255,213,94,.72)" : "rgba(111,241,255,.38)";
        context.fillRect(point.x, point.y, index % 8 === 0 ? 1.5 : 0.7, index % 8 === 0 ? 1.5 : 0.7);
      }

      const nodeLocations: Array<[number, number]> = [[48, 19], [51, -1], [25, 55], [1, 37], [35, 105], [19, 77], [-26, 28], [-34, 151], [40, -74], [-23, -46]];
      const nodes = nodeLocations.map(([lat, lon]) => {
        const point = project(lat, lon, rotation, cx, cy, radius);
        return { ...point, visible: point.z > 0.08 };
      });
      context.strokeStyle = `${accent}55`;
      context.lineWidth = 0.7;
      nodes.forEach((node, index) => {
        const next = nodes[(index + 2) % nodes.length];
        if (!node.visible || !next.visible) return;
        context.beginPath();
        context.moveTo(node.x, node.y);
        context.quadraticCurveTo(cx, cy - radius * 0.22, next.x, next.y);
        context.stroke();
      });
      nodes.forEach((node, index) => {
        if (!node.visible) return;
        const pulse = 1.6 + (Math.sin(elapsed * 0.004 + index) + 1) * (state === "working" ? 1.15 : 0.5);
        context.beginPath();
        context.arc(node.x, node.y, pulse, 0, Math.PI * 2);
        context.fillStyle = index % 3 === 0 ? "#ffe188" : "#d5fbff";
        context.shadowColor = accent;
        context.shadowBlur = 10;
        context.fill();
      });

      const terminator = context.createLinearGradient(cx - radius * 0.25, cy, cx + radius, cy);
      terminator.addColorStop(0, "rgba(0,0,0,0)");
      terminator.addColorStop(0.56, "rgba(0,5,12,.08)");
      terminator.addColorStop(1, "rgba(0,3,8,.7)");
      context.fillStyle = terminator;
      context.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);
      context.restore();

      context.beginPath();
      context.arc(cx, cy, radius, 0, Math.PI * 2);
      const rim = context.createLinearGradient(cx - radius, cy - radius, cx + radius, cy + radius);
      rim.addColorStop(0, "#d0fbff");
      rim.addColorStop(0.34, "#42dcff");
      rim.addColorStop(0.72, "#1185b0");
      rim.addColorStop(1, "#063247");
      context.strokeStyle = rim;
      context.lineWidth = 1.7;
      context.shadowColor = accent;
      context.shadowBlur = state === "idle" ? 15 : 26;
      context.stroke();
      context.shadowBlur = 0;

      context.beginPath();
      context.arc(cx - radius * 0.3, cy - radius * 0.32, radius * 0.035, 0, Math.PI * 2);
      context.fillStyle = "rgba(255,255,255,.8)";
      context.shadowColor = "#bdf8ff";
      context.shadowBlur = 20;
      context.fill();
      context.shadowBlur = 0;

      drawOrbit(cx, cy, radius, elapsed, true);
      frame = requestAnimationFrame(draw);
    };
    frame = requestAnimationFrame(draw);
    return () => {
      cancelAnimationFrame(frame);
      observer.disconnect();
    };
  }, [state]);
  return <canvas className="living-core-canvas" ref={canvasRef} aria-hidden="true" />;
}

function CinematicEarthVisual({ state }: { state: CoreState }) {
  const mountRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const mount = mountRef.current;
    if (!mount) return;
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 100);
    camera.position.set(0, 0.04, 6.75);
    const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true, powerPreference: "high-performance" });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.28;
    renderer.setClearColor(0x000000, 0);
    mount.appendChild(renderer.domElement);

    const textureLoader = new THREE.TextureLoader();
    const allIsOneMap = textureLoader.load("/earth/all-is-one-world-360.png");
    allIsOneMap.colorSpace = THREE.SRGBColorSpace;
    const earthMap = textureLoader.load("/earth/earth-atmos-2048.jpg");
    earthMap.colorSpace = THREE.SRGBColorSpace;
    const normalMap = textureLoader.load("/earth/earth-normal-2048.jpg");
    const specularMap = textureLoader.load("/earth/earth-specular-2048.jpg");
    const cloudMap = textureLoader.load("/earth/earth-clouds-1024.png");
    const ringSurfaceMap = textureLoader.load("/ring/all-is-one-ring-strip-v1.png");
    ringSurfaceMap.colorSpace = THREE.SRGBColorSpace;
    ringSurfaceMap.wrapS = THREE.RepeatWrapping;
    ringSurfaceMap.wrapT = THREE.RepeatWrapping;
    ringSurfaceMap.minFilter = THREE.LinearMipmapLinearFilter;
    ringSurfaceMap.magFilter = THREE.LinearFilter;
    ringSurfaceMap.anisotropy = renderer.capabilities.getMaxAnisotropy();

    const globeGroup = new THREE.Group();
    globeGroup.rotation.z = -0.09;
    scene.add(globeGroup);

    const earthMaterial = new THREE.ShaderMaterial({
      uniforms: {
        map: { value: allIsOneMap },
        lightDirection: { value: new THREE.Vector3(-0.45, 0.62, 0.72).normalize() },
        time: { value: 0 },
      },
      vertexShader: `
        varying vec2 vUv;
        varying vec3 vNormalView;
        varying vec3 vWorldNormal;
        void main() {
          vUv = uv;
          vWorldNormal = normalize(mat3(modelMatrix) * normal);
          vNormalView = normalize(normalMatrix * normal);
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }
      `,
      fragmentShader: `
        uniform sampler2D map;
        uniform vec3 lightDirection;
        uniform float time;
        varying vec2 vUv;
        varying vec3 vNormalView;
        varying vec3 vWorldNormal;
        void main() {
          vec3 tex = texture2D(map, vUv).rgb;
          float sun = max(dot(normalize(vWorldNormal), lightDirection), 0.0);
          float shade = 0.94 + pow(sun, 0.78) * 0.34;
          vec3 color = tex * shade;
          float rim = pow(1.0 - abs(vNormalView.z), 3.2);
          color += rim * vec3(0.02, 0.76, 1.0) * 1.12;
          gl_FragColor = vec4(color, 1.0);
        }
      `,
    });
    const sphere = new THREE.Mesh(new THREE.SphereGeometry(1.48, 96, 64), earthMaterial);
    globeGroup.add(sphere);

    const physicalDetail = new THREE.Mesh(
      new THREE.SphereGeometry(1.485, 96, 64),
      new THREE.MeshPhongMaterial({
        map: earthMap,
        normalMap,
        normalScale: new THREE.Vector2(0.35, 0.35),
        specularMap,
        specular: new THREE.Color(0x3ddfff),
        shininess: 18,
        transparent: true,
        opacity: 0.025,
        blending: THREE.AdditiveBlending,
        depthWrite: false,
      }),
    );
    globeGroup.add(physicalDetail);

    const clouds = new THREE.Mesh(
      new THREE.SphereGeometry(1.51, 96, 64),
      new THREE.MeshPhongMaterial({
        alphaMap: cloudMap,
        color: new THREE.Color(0xbffaff),
        transparent: true,
        opacity: 0.16,
        blending: THREE.AdditiveBlending,
        depthWrite: false,
      }),
    );
    clouds.visible = false;

    const network = new THREE.LineSegments(
      new THREE.WireframeGeometry(new THREE.SphereGeometry(1.525, 34, 22)),
      new THREE.LineBasicMaterial({ color: 0x31ddff, transparent: true, opacity: 0.2, blending: THREE.AdditiveBlending }),
    );
    globeGroup.add(network);

    const nodePositions: number[] = [];
    const nodeColors: number[] = [];
    for (let index = 0; index < 86; index += 1) {
      const phi = Math.acos(-1 + (2 * index) / 86);
      const theta = Math.sqrt(86 * Math.PI) * phi;
      const radius = 1.545;
      nodePositions.push(radius * Math.cos(theta) * Math.sin(phi), radius * Math.sin(theta) * Math.sin(phi), radius * Math.cos(phi));
      const gold = index % 9 === 0;
      nodeColors.push(gold ? 1 : 0.1, gold ? 0.68 : 0.85, gold ? 0.16 : 1);
    }
    const nodeGeometry = new THREE.BufferGeometry();
    nodeGeometry.setAttribute("position", new THREE.Float32BufferAttribute(nodePositions, 3));
    nodeGeometry.setAttribute("color", new THREE.Float32BufferAttribute(nodeColors, 3));
    const nodes = new THREE.Points(nodeGeometry, new THREE.PointsMaterial({
      size: 0.035,
      vertexColors: true,
      transparent: true,
      opacity: 0.92,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    }));
    globeGroup.add(nodes);

    const atmosphere = new THREE.Mesh(
      new THREE.SphereGeometry(1.61, 64, 48),
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        transparent: true,
        blending: THREE.AdditiveBlending,
        depthWrite: false,
        vertexShader: `
          varying vec3 vNormalView;
          void main() {
            vNormalView = normalize(normalMatrix * normal);
            gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
          }
        `,
        fragmentShader: `
          varying vec3 vNormalView;
          void main() {
            float intensity = pow(0.72 - dot(vNormalView, vec3(0.0, 0.0, 1.0)), 2.2);
            gl_FragColor = vec4(0.02, 0.72, 1.0, 1.0) * intensity;
          }
        `,
      }),
    );
    scene.add(atmosphere);

    const createRibbonGeometry = () => {
      const segments = 256;
      const profileSegments = 24;
      const radius = 1.92;
      const halfWidth = 0.045;
      const halfThickness = 0.19;
      const positions: number[] = [];
      const uvs: number[] = [];
      const indices: number[] = [];
      for (let index = 0; index <= segments; index += 1) {
        const u = index / segments;
        const angle = u * Math.PI * 2;
        for (let profile = 0; profile <= profileSegments; profile += 1) {
          const profileAngle = (profile / profileSegments) * Math.PI * 2;
          const profileCosine = Math.cos(profileAngle);
          const outerBulge = Math.pow(Math.max(profileCosine, 0), 1.65) * 0.035;
          const radialOffset = profileCosine * halfWidth + outerBulge;
          const z = Math.sin(profileAngle) * halfThickness;
          const ringRadius = radius + radialOffset;
          positions.push(Math.cos(angle) * ringRadius, Math.sin(angle) * ringRadius, z);
          // A monotonic profile coordinate lets the shader address the outer
          // face, top edge, inner face and bottom edge independently.
          uvs.push(u, profile / profileSegments);
        }
      }
      const row = profileSegments + 1;
      for (let index = 0; index < segments; index += 1) {
        for (let profile = 0; profile < profileSegments; profile += 1) {
          const a = index * row + profile;
          const b = a + row;
          const c = b + 1;
          const d = a + 1;
          indices.push(a, b, d, b, c, d);
        }
      }
      const geometry = new THREE.BufferGeometry();
      geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
      geometry.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
      geometry.setIndex(indices);
      geometry.computeVertexNormals();
      return geometry;
    };
    const ringCarrier = new THREE.Group();
    const ringPlane = new THREE.Group();
    ringPlane.rotation.x = -1.12;
    ringCarrier.rotation.z = 0.22;
    ringCarrier.add(ringPlane);
    scene.add(ringCarrier);
    const ribbonMaterial = new THREE.ShaderMaterial({
      uniforms: {
        map: { value: ringSurfaceMap },
      },
      side: THREE.DoubleSide,
      vertexShader: `
        varying vec2 vUv;
        varying vec3 vNormalView;
        void main() {
          vUv = uv;
          vNormalView = normalize(normalMatrix * normal);
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }
      `,
      fragmentShader: `
        uniform sampler2D map;
        varying vec2 vUv;
        varying vec3 vNormalView;
        vec3 closedV1Cell(float u, float panelV) {
          float seamWidth = 0.12;
          vec3 current = texture2D(map, vec2(u, panelV)).rgb;
          if (u > 1.0 - seamWidth) {
            float t = (u - (1.0 - seamWidth)) / seamWidth;
            vec3 next = texture2D(map, vec2(t, panelV)).rgb;
            current = mix(current, next, smoothstep(0.0, 1.0, t));
          }
          return current;
        }
        vec3 v1Surface(float ringU, float surfaceV, float repetitions, float phase) {
          float panelV = mix(0.18, 0.82, clamp(surfaceV, 0.0, 1.0));
          float baseU = fract(ringU * repetitions + phase);
          float denseU = fract(ringU * repetitions * 1.5 + phase);
          float edgeDensity = smoothstep(0.56, 0.96, abs(surfaceV - 0.5) * 2.0);
          vec3 regular = closedV1Cell(baseU, panelV);
          vec3 dense = closedV1Cell(denseU, panelV);
          return mix(regular, dense, edgeDensity * 0.72);
        }
        void main() {
          float p = vUv.y;
          float curve = pow(1.0 - abs(vNormalView.z), 2.2);
          vec3 warmGold = vec3(1.0, 0.42, 0.018);
          vec3 brightGold = vec3(1.0, 0.80, 0.18);
          vec3 color;

          if (p < 0.223 || p > 0.777) {
            // Outer face: bottom edge -> outer centre -> top edge.
            float outerV = p > 0.777 ? (p - 0.777) / 0.446 : 0.5 + p / 0.446;
            vec3 base = v1Surface(vUv.x, outerV, 7.0, 0.0);
            float luminance = dot(base, vec3(0.2126, 0.7152, 0.0722));
            float nodeGlow = smoothstep(0.42, 0.82, luminance);
            color = base * vec3(2.01, 1.62, 1.08) + brightGold * (nodeGlow * 0.39 + curve * 0.035);
          } else if (p > 0.277 && p < 0.723) {
            // Inner face follows the same physical direction with a phase
            // shift, so it is neither mirrored nor an obvious duplicate.
            float innerV = (p - 0.277) / 0.446;
            vec3 base = v1Surface(vUv.x, innerV, 6.0, 0.37);
            float luminance = dot(base, vec3(0.2126, 0.7152, 0.0722));
            float nodeGlow = smoothstep(0.42, 0.82, luminance);
            color = base * vec3(1.83, 1.53, 1.05) + brightGold * (nodeGlow * 0.33 + curve * 0.03);
          } else {
            // The two V1 faces meet in a rounded, luminous gold edge strip.
            float edgeT = p <= 0.277 ? (p - 0.223) / 0.054 : (p - 0.723) / 0.054;
            float crown = pow(sin(clamp(edgeT, 0.0, 1.0) * 3.14159265), 0.58);
            color = mix(warmGold, brightGold, 0.42 + crown * 0.48);
            color += brightGold * (0.10 + curve * 0.08);
          }
          gl_FragColor = vec4(color, 1.0);
        }
      `,
    });
    const ribbon = new THREE.Mesh(createRibbonGeometry(), ribbonMaterial);
    ringPlane.add(ribbon);

    scene.add(new THREE.AmbientLight(0x66cfff, 0.62));
    const keyLight = new THREE.DirectionalLight(0xd8fbff, 3.1);
    keyLight.position.set(-3, 3, 5);
    scene.add(keyLight);
    const goldLight = new THREE.PointLight(0xffa51e, 24, 10);
    goldLight.position.set(2.5, -1, 2.5);
    scene.add(goldLight);

    const resize = () => {
      const rect = mount.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = Math.max(1, rect.width) / Math.max(1, rect.height);
      camera.updateProjectionMatrix();
    };
    const observer = new ResizeObserver(resize);
    observer.observe(mount);
    resize();

    let animationFrame = 0;
    const startTime = performance.now();
    const render = (now: number) => {
      const elapsed = reducedMotion ? 0 : (now - startTime) / 1000;
      const earthSpeed = state === "idle" ? 0 : state === "speaking" ? 0.16 : 0.085;
      globeGroup.rotation.y = -1.55 + elapsed * earthSpeed;
      clouds.rotation.y = elapsed * (earthSpeed * 1.13);
      // Preview: rotate the complete inclined ring plane 360 degrees around
      // the globe while its surface continues spinning in the opposite sense.
      const orbitSpeed = state === "idle" ? 0 : state === "speaking" ? 0.12 : 0.055;
      ringCarrier.position.set(0, 0, 0);
      ringCarrier.rotation.x = 0;
      ringCarrier.rotation.y = -elapsed * orbitSpeed;
      ringCarrier.rotation.z = 0.22;
      ribbon.rotation.z = state === "idle" ? 0 : -elapsed * earthSpeed;
      const voiceScale = state === "speaking" ? 1 + Math.sin(elapsed * 11) * 0.035 : 1;
      ringPlane.scale.set(1, voiceScale, 1);
      nodes.material.opacity = state === "working" || state === "speaking" ? 0.72 + Math.sin(elapsed * 2.8) * 0.22 : 0.56;
      earthMaterial.uniforms.time.value = elapsed;
      renderer.render(scene, camera);
      animationFrame = requestAnimationFrame(render);
    };
    animationFrame = requestAnimationFrame(render);

    return () => {
      cancelAnimationFrame(animationFrame);
      observer.disconnect();
      renderer.dispose();
      allIsOneMap.dispose();
      earthMap.dispose();
      normalMap.dispose();
      specularMap.dispose();
      cloudMap.dispose();
      ringSurfaceMap.dispose();
      scene.traverse((object: any) => {
        object.geometry?.dispose?.();
        if (Array.isArray(object.material)) object.material.forEach((material: any) => material.dispose?.());
        else object.material?.dispose?.();
      });
      renderer.domElement.remove();
    };
  }, [state]);
  return (
    <div className={`cinematic-earth cinematic-earth-${state}`} aria-hidden="true" ref={mountRef}>
      <small className="earth-source">ALL-is-One 360° WebGL · Preview</small>
    </div>
  );
}

const surfaceContent: Record<string, {
  eyebrow: string;
  title: string;
  description: string;
  cards: Array<{ title: string; detail: string; status: string; tone: string }>;
}> = {
  Beszélgetés: {
    eyebrow: "CORE INTERAKCIÓ",
    title: "Beszélgetési központ",
    description: "Írott és később hangalapú kapcsolat a Core-ral, látható provider- és adatkezelési állapottal.",
    cards: [
      { title: "Aktív munkamenet", detail: "Helyi beszélgetés · 6 üzenet", status: "Folyamatban", tone: "green" },
      { title: "AI-provider", detail: "Helyi szimulátor · külső adatküldés nélkül", status: "Preview", tone: "blue" },
      { title: "Függő kérdés", detail: "Nincs tisztázásra váró Core-kérés", status: "Tiszta", tone: "gold" },
    ],
  },
  Aktivitás: {
    eyebrow: "ESEMÉNYNAPLÓ",
    title: "Élő aktivitás",
    description: "A Core döntései, Agent-műveletek és rendszeresemények közös, szűrhető idővonala.",
    cards: [
      { title: "Core", detail: "Döntési folyamat befejezve · 14:30", status: "Rendben", tone: "green" },
      { title: "Hálózat", detail: "Kapcsolatok ellenőrizve · 14:31", status: "Stabil", tone: "blue" },
      { title: "Jóváhagyás", detail: "2 műveleti javaslat felhasználói döntésre vár", status: "Figyelmet kér", tone: "gold" },
    ],
  },
  Képességek: {
    eyebrow: "KÉPESSÉGTÁR",
    title: "Képességek és Agentek",
    description: "A felfedezett, elérhető és engedélyezett képességek állapota — közvetlen végrehajtás nélkül.",
    cards: [
      { title: "Rendszerfigyelés", detail: "CPU, memória, tárhely és hálózati állapot", status: "Elérhető", tone: "green" },
      { title: "Vizuális Agent", detail: "Dashboard és vizuális élmény tervezése", status: "Aktív", tone: "blue" },
      { title: "Automatizálás", detail: "Munkafolyamatok Core-jóváhagyással", status: "Korlátozott", tone: "gold" },
    ],
  },
  Integrációk: {
    eyebrow: "KAPCSOLATI RÉTEG",
    title: "Programok és AI-providerek",
    description: "A helyi programok, platformadapterek és intelligenciaszolgáltatók kapcsolati állapota.",
    cards: [
      { title: "macOS adapter", detail: "Helyi rendszerkapcsolat", status: "Szimulált", tone: "green" },
      { title: "Hangrendszer", detail: "Bemenet és rendszerhangok", status: "Előkészítve", tone: "blue" },
      { title: "AI-providerek", detail: "Nincs valódi provider bekötve ebben a preview-ban", status: "Nincs kapcsolat", tone: "gold" },
    ],
  },
  Engedélyek: {
    eyebrow: "CORE POLICY",
    title: "Engedélyek és jóváhagyások",
    description: "A műveleti javaslatok következménye és tulajdonosi jóváhagyása egyetlen ellenőrzött felületen.",
    cards: [
      { title: "Fájlművelet", detail: "1 szimulált módosítási javaslat", status: "Jóváhagyásra vár", tone: "gold" },
      { title: "Rendszerművelet", detail: "1 szimulált beállítási javaslat", status: "Jóváhagyásra vár", tone: "gold" },
      { title: "Automatikus műveletek", detail: "Csak alacsony kockázatú műveletek", status: "Korlátozott", tone: "green" },
    ],
  },
  Beállítások: {
    eyebrow: "SZEMÉLYRE SZABÁS",
    title: "Beállítási központ",
    description: "Megjelenés, widgetek, hang, Agentek, providerek, biztonság és diagnosztika kereshető helyen.",
    cards: [
      { title: "Megjelenés", detail: "Sötét téma · kék–arany–zöld állapotnyelv", status: "Személyre szabható", tone: "blue" },
      { title: "Dashboard és widgetek", detail: "Elrendezés, méret és képernyőszél", status: "Helyi profil", tone: "green" },
      { title: "Biztonság és adatvédelem", detail: "Tulajdonosi és Core-szabályok", status: "Védett", tone: "gold" },
    ],
  },
};

function SurfaceView({ name }: { name: string }) {
  const content = surfaceContent[name];
  if (!content) return null;
  return (
    <section className="surface-view" aria-labelledby="surface-title">
      <header className="surface-hero glass-panel">
        <p className="eyebrow">{content.eyebrow}</p>
        <h2 id="surface-title">{content.title}</h2>
        <p>{content.description}</p>
        <span className="surface-preview-badge">Szimulált felületi váz</span>
      </header>
      <div className="surface-card-grid">
        {content.cards.map((card) => (
          <article className="surface-card glass-panel" key={card.title}>
            <span className={`surface-status status-${card.tone}`}>{card.status}</span>
            <h3>{card.title}</h3>
            <p>{card.detail}</p>
            <button type="button">Megnyitás</button>
          </article>
        ))}
      </div>
      <section className="surface-placeholder glass-panel">
        <div>
          <p className="eyebrow">KÖVETKEZŐ BEKÖTÉSI PONT</p>
          <h3>Dashboard Gateway</h3>
          <p>A felület készen áll a platformfüggetlen View Model eseményeinek fogadására.</p>
        </div>
        <span>UI → Gateway → Core</span>
      </section>
    </section>
  );
}

function ChatView({
  dataRoute,
  message,
  messages,
  provider,
  onDataRoute,
  onMessage,
  onProvider,
  onSend,
  onSendSuggestion,
}: {
  dataRoute: string;
  message: string;
  messages: string[];
  provider: string;
  onDataRoute: (value: string) => void;
  onMessage: (value: string) => void;
  onProvider: (value: string) => void;
  onSend: () => void;
  onSendSuggestion: (value: string) => void;
}) {
  const transcriptRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    transcriptRef.current?.scrollTo({ top: transcriptRef.current.scrollHeight, behavior: "smooth" });
  }, [messages]);
  return (
    <section className="chat-workspace">
      <header className="chat-workspace-header glass-panel">
        <div>
          <p className="eyebrow">CORE INTERAKCIÓ</p>
          <h2>Beszélgetési központ</h2>
          <p>Minden kérés a Gatewayen keresztül jut a Core-hoz; ez a nézet még szimulált válaszokat használ.</p>
        </div>
        <div className="chat-routing">
          <label>Provider
            <select aria-label="AI-provider" value={provider} onChange={(event) => onProvider(event.target.value)}>
              <option>Helyi szimulátor</option>
              <option>Automatikus választás</option>
              <option>Külső provider · nincs bekötve</option>
            </select>
          </label>
          <label>Adatútvonal
            <select aria-label="Adatútvonal" value={dataRoute} onChange={(event) => onDataRoute(event.target.value)}>
              <option>Csak helyi</option>
              <option>Jóváhagyással távoli</option>
            </select>
          </label>
        </div>
      </header>

      <div className="chat-workspace-grid">
        <section className="chat-main glass-panel" aria-label="Beszélgetés">
          <div className="chat-transcript" aria-live="polite" ref={transcriptRef}>
            <div className="chat-system-note"><span>✓</span> Preview munkamenet · nincs valódi providerhívás</div>
            <div className="chat-bubble assistant">
              <span className="assistant-mark">◉</span>
              <div>
                <p>Készen állok. Mit szeretnél ellenőrizni vagy megtervezni?</p>
                <p className="inline-suggestions">
                  Például megkérdezheted:{" "}
                  {["Mutasd a rendszer állapotát", "Milyen Agentek érhetők el?", "Mi vár jóváhagyásra?"].map((item, index) => (
                    <span key={item}>
                      {index > 0 && " · "}
                      <button onClick={() => onSendSuggestion(item)} type="button">{item}</button>
                    </span>
                  ))}
                </p>
                <small>ALL-is-One Core · szimulált</small>
              </div>
            </div>
            {messages.map((item, index) => (
              <div className="chat-turn" key={`${item}-${index}`}>
                <div className="chat-bubble user"><p>{item}</p><small>most</small></div>
                <div className="chat-bubble assistant simulated-reply">
                  <span className="assistant-mark">◉</span>
                  <div>
                    <p>
                      A Preview állapot alapján feldolgoztam a kérésedet. A rendszer stabil,
                      a kapcsolódó adatok pedig csak helyi, szimulált forrásból származnak.
                    </p>
                    <p className="inline-suggestions">
                      Innen továbbléphetsz:{" "}
                      {["Részletes állapot megnyitása", "Kapcsolódó Agentek megtekintése", "Jóváhagyások ellenőrzése"].map((suggestion, suggestionIndex) => (
                        <span key={suggestion}>
                          {suggestionIndex > 0 && " · "}
                          <button onClick={() => onSendSuggestion(suggestion)} type="button">{suggestion}</button>
                        </span>
                      ))}
                    </p>
                    <small>ALL-is-One Core · szimulált válasz</small>
                  </div>
                </div>
              </div>
            ))}
          </div>
          <div className="chat-composer-large">
            <button aria-label="Hangbevitel" type="button">⌁</button>
            <textarea
              aria-label="Üzenet a Core számára"
              onChange={(event) => onMessage(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter" && !event.shiftKey) {
                  event.preventDefault();
                  onSend();
                }
              }}
              placeholder="Kérdezz vagy adj utasítást a Core-nak…"
              value={message}
            />
            <button className="chat-send-large" aria-label="Üzenet küldése" onClick={onSend} type="button">↑</button>
          </div>
        </section>

        <aside className="chat-context">
          <section className="glass-panel">
            <p className="eyebrow">AKTÍV ÚTVONAL</p>
            <h3>{provider}</h3>
            <span className="route-badge">{dataRoute}</span>
            <p>A Core választ providert és minden külső adatküldés előtt érvényesíti a szabályokat.</p>
          </section>
          <section className="glass-panel approval-preview">
            <p className="eyebrow">MŰVELETI JAVASLAT</p>
            <strong>2</strong>
            <h3>jóváhagyásra vár</h3>
            <p>A chat csak javaslatot hoz létre; végrehajtást nem indít közvetlenül.</p>
            <button type="button">Javaslatok megtekintése</button>
          </section>
        </aside>
      </div>
    </section>
  );
}

function CapabilitiesView() {
  const [filter, setFilter] = useState("Összes");
  const agents = [
    { name: "Core Orchestrator", role: "Döntések és feladatirányítás", state: "Aktív", tone: "green", capabilities: ["Tervezés", "Jóváhagyás", "Delegálás"] },
    { name: "Visual Agent", role: "Felületek és vizuális élmény", state: "Aktív", tone: "blue", capabilities: ["Dashboard", "Animáció", "Akadálymentesség"] },
    { name: "System Agent", role: "Helyi rendszermegfigyelés", state: "Korlátozott", tone: "gold", capabilities: ["Monitorok", "Diagnosztika", "Javaslat"] },
  ];
  const capabilityRows = [
    ["Fájlrendszer olvasása", "Elérhető", "Core policy", "Helyi"],
    ["Fájl módosítása", "Jóváhagyással", "Tulajdonos", "Helyi"],
    ["Program vezérlése", "Korlátozott", "Platformadapter", "Helyi"],
    ["AI-provider használata", "Nincs bekötve", "Provider gateway", "Külső"],
    ["Távoli hozzáférés", "Tervezett", "Trust + VPN", "Távoli"],
  ];
  const visibleRows = filter === "Összes" ? capabilityRows : capabilityRows.filter((row) => row[3] === filter);
  return (
    <section className="capabilities-view">
      <header className="capabilities-header glass-panel">
        <div>
          <p className="eyebrow">KÉPESSÉGTÁR</p>
          <h2>Képességek és Agentek</h2>
          <p>Átlátható állapotkép arról, mi észlelt, elérhető, engedélyezett vagy korlátozott.</p>
        </div>
        <div className="capability-summary">
          <span><strong>3</strong> Agent</span>
          <span><strong>5</strong> képesség</span>
          <span><strong>0</strong> közvetlen végrehajtás</span>
        </div>
      </header>

      <section className="agent-section">
        <div className="view-section-heading"><div><p className="eyebrow">AGENTEK</p><h3>Aktív szereplők</h3></div><span>Szimulált állapot</span></div>
        <div className="agent-grid">
          {agents.map((agent) => (
            <article className="agent-card glass-panel" key={agent.name}>
              <div className="agent-card-top"><span className={`agent-avatar agent-${agent.tone}`}>{agent.name.slice(0, 1)}</span><span className={`surface-status status-${agent.tone}`}>{agent.state}</span></div>
              <h3>{agent.name}</h3>
              <p>{agent.role}</p>
              <div className="agent-tags">{agent.capabilities.map((item) => <span key={item}>{item}</span>)}</div>
              <button type="button">Részletek és engedélyek</button>
            </article>
          ))}
        </div>
      </section>

      <section className="capability-table-panel glass-panel">
        <div className="view-section-heading">
          <div><p className="eyebrow">KÉPESSÉGEK</p><h3>Elérhetőség és végrehajtási határ</h3></div>
          <div className="capability-filters" role="group" aria-label="Képességszűrő">
            {["Összes", "Helyi", "Külső", "Távoli"].map((item) => <button className={filter === item ? "active" : ""} onClick={() => setFilter(item)} type="button" key={item}>{item}</button>)}
          </div>
        </div>
        <div className="capability-table" role="table" aria-label="Képességek">
          <div className="capability-row capability-head" role="row"><span>Képesség</span><span>Állapot</span><span>Végrehajtási út</span><span>Tér</span></div>
          {visibleRows.map(([name, state, path, space]) => (
            <div className="capability-row" role="row" key={name}><strong>{name}</strong><span>{state}</span><span>{path}</span><span>{space}</span></div>
          ))}
        </div>
      </section>
    </section>
  );
}

function IntegrationsView() {
  const [category, setCategory] = useState("Összes");
  const items = [
    { name: "macOS adapter", category: "Platform", icon: "⌘", status: "Szimulált", tone: "green", detail: "A natív rendszerfunkciók későbbi, Core-on átmenő végrehajtási rétege.", route: "Helyi · platformadapter" },
    { name: "Hangrendszer", category: "Program", icon: "◌", status: "Előkészítve", tone: "blue", detail: "Mikrofon, rendszerhangok és hangvezérelt vizualizáció kapcsolata.", route: "Helyi · engedélyköteles" },
    { name: "Fájlrendszer", category: "Program", icon: "▱", status: "Korlátozott", tone: "gold", detail: "Olvasási és módosítási szándékok, tulajdonosi jóváhagyási határral.", route: "Helyi · Core policy" },
    { name: "Helyi AI", category: "AI-provider", icon: "◎", status: "Tervezett", tone: "blue", detail: "Eszközön futó modell, külső adatküldés nélkül.", route: "Helyi · provider gateway" },
    { name: "Felhős AI-provider", category: "AI-provider", icon: "◇", status: "Nincs bekötve", tone: "gold", detail: "Távoli intelligenciaszolgáltatás, csak látható adatútvonallal és szabályellenőrzéssel.", route: "Külső · jóváhagyással" },
    { name: "Távoli kliens", category: "Távoli", icon: "⌁", status: "Későbbi fázis", tone: "gold", detail: "Hitelesített eszközös és webes hozzáférés VPN-en keresztül.", route: "Távoli · Trust + VPN" },
  ];
  const visibleItems = category === "Összes" ? items : items.filter((item) => item.category === category);
  return (
    <section className="integrations-view">
      <header className="integrations-header glass-panel">
        <div>
          <p className="eyebrow">KAPCSOLATI RÉTEG</p>
          <h2>Programok és AI-providerek</h2>
          <p>A felület minden kapcsolatot jelez, de a tényleges kérések kizárólag a Gatewayen és a Core-on haladhatnak át.</p>
        </div>
        <div className="integration-health">
          <span><i className="event-green" /> 1 előkészítve</span>
          <span><i className="event-gold" /> 5 tervezett vagy korlátozott</span>
        </div>
      </header>

      <div className="integration-toolbar">
        <div className="integration-filters" role="group" aria-label="Integrációszűrő">
          {["Összes", "Platform", "Program", "AI-provider", "Távoli"].map((item) => (
            <button className={category === item ? "active" : ""} onClick={() => setCategory(item)} type="button" key={item}>{item}</button>
          ))}
        </div>
        <button className="add-integration" type="button"><span>＋</span> Kapcsolat hozzáadása</button>
      </div>

      <div className="integration-grid">
        {visibleItems.map((item) => (
          <article className="integration-item glass-panel" key={item.name}>
            <div className="integration-item-top">
              <span className={`integration-icon integration-${item.tone}`}>{item.icon}</span>
              <span className={`surface-status status-${item.tone}`}>{item.status}</span>
            </div>
            <p className="eyebrow">{item.category}</p>
            <h3>{item.name}</h3>
            <p>{item.detail}</p>
            <div className="integration-route"><span>Útvonal</span><strong>{item.route}</strong></div>
            <button type="button">Részletek és beállítások</button>
          </article>
        ))}
      </div>

      <section className="gateway-boundary glass-panel">
        <span className="gateway-node">UI</span><i>→</i><span className="gateway-node">Gateway</span><i>→</i><span className="gateway-node core-node">Core</span><i>→</i><span className="gateway-node">Adapter / Provider</span>
        <p>Nincs közvetlen UI → program vagy UI → provider kapcsolat.</p>
      </section>
    </section>
  );
}

function PermissionsView() {
  const proposals = [
    { id: 1, title: "Dashboard-beállítás mentése", source: "Visual Agent", risk: "Alacsony", tone: "green", consequence: "A helyi felületi profil frissül ezen az eszközön.", reversible: "Igen · alaphelyzet visszaállítható", scope: "Helyi beállítások" },
    { id: 2, title: "Fájl módosítása", source: "System Agent", risk: "Közepes", tone: "gold", consequence: "Egy projektfájl tartalma megváltozik. A Preview nem hajtja végre.", reversible: "Igen · verzióból visszaállítható", scope: "1 kijelölt fájl" },
    { id: 3, title: "Külső provider használata", source: "Core Orchestrator", risk: "Magas", tone: "red", consequence: "A kijelölt beszélgetési tartalom elhagyhatja a helyi eszközt.", reversible: "Nem · az elküldött adat nem hívható vissza", scope: "Aktuális munkamenet" },
  ];
  const [selectedId, setSelectedId] = useState(1);
  const [confirmed, setConfirmed] = useState(false);
  const [decision, setDecision] = useState("");
  const selected = proposals.find((proposal) => proposal.id === selectedId) ?? proposals[0];
  function decide(value: string) {
    setDecision(`${selected.title}: ${value} · szimulált döntés`);
    setConfirmed(false);
  }
  return (
    <section className="permissions-view">
      <header className="permissions-header glass-panel">
        <div>
          <p className="eyebrow">CORE POLICY</p>
          <h2>Engedélyek és jóváhagyások</h2>
          <p>A felület következményt mutat és tulajdonosi szándékot közvetít; közvetlenül semmit nem hajt végre.</p>
        </div>
        <div className="permission-count"><strong>3</strong><span>függő javaslat</span></div>
      </header>

      {decision && <div className="decision-toast" role="status"><span>✓</span>{decision}<button aria-label="Értesítés bezárása" onClick={() => setDecision("")} type="button">×</button></div>}

      <div className="permissions-grid">
        <section className="proposal-list glass-panel" aria-label="Műveleti javaslatok">
          <div className="proposal-list-heading"><div><p className="eyebrow">DÖNTÉSRE VÁR</p><h3>Műveleti javaslatok</h3></div><button type="button">Szűrés</button></div>
          {proposals.map((proposal) => (
            <button className={selectedId === proposal.id ? "proposal-row active" : "proposal-row"} onClick={() => { setSelectedId(proposal.id); setConfirmed(false); }} type="button" key={proposal.id}>
              <span className={`proposal-risk risk-${proposal.tone}`} />
              <span><strong>{proposal.title}</strong><small>{proposal.source} · {proposal.scope}</small></span>
              <em className={`surface-status status-${proposal.tone}`}>{proposal.risk}</em>
            </button>
          ))}
        </section>

        <section className="proposal-detail glass-panel" aria-live="polite">
          <div className="proposal-detail-heading">
            <div><p className="eyebrow">KÖVETKEZMÉNY-ELŐNÉZET</p><h3>{selected.title}</h3></div>
            <span className={`surface-status status-${selected.tone}`}>{selected.risk} kockázat</span>
          </div>
          <dl>
            <div><dt>Kezdeményező</dt><dd>{selected.source}</dd></div>
            <div><dt>Hatókör</dt><dd>{selected.scope}</dd></div>
            <div><dt>Várható következmény</dt><dd>{selected.consequence}</dd></div>
            <div><dt>Visszavonhatóság</dt><dd>{selected.reversible}</dd></div>
            <div><dt>Végrehajtási út</dt><dd>UI → Gateway → Core → engedélyezett adapter</dd></div>
          </dl>
          {selected.risk === "Magas" && (
            <label className="high-risk-confirm"><input checked={confirmed} onChange={(event) => setConfirmed(event.target.checked)} type="checkbox" /><span><strong>Értem a következményt</strong><small>A jóváhagyás csak ezután válik elérhetővé.</small></span></label>
          )}
          <div className="permission-actions">
            <button className="reject-action" onClick={() => decide("elutasítva")} type="button">Elutasítás</button>
            <button className="approve-action" disabled={selected.risk === "Magas" && !confirmed} onClick={() => decide("jóváhagyva")} type="button">Jóváhagyás Preview-ban</button>
          </div>
          <p className="permission-disclaimer">Ez a prototípus nem végez valódi fájl-, rendszer- vagy provider-műveletet.</p>
        </section>
      </div>
    </section>
  );
}

function ActivityView() {
  const events = [
    { id: 1, category: "Core", title: "Döntési folyamat befejezve", detail: "A Core szimulált választ készített a helyi munkamenetben.", time: "14:31", result: "Sikeres", tone: "green", source: "Core Orchestrator", route: "Chat → Gateway → Core" },
    { id: 2, category: "Agent", title: "Visual Agent állapotot frissített", detail: "A Dashboard vizuális állapota Folyamatban módra váltott.", time: "14:30", result: "Sikeres", tone: "blue", source: "Visual Agent", route: "View Model → Dashboard" },
    { id: 3, category: "Rendszer", title: "Helyi monitorok ellenőrizve", detail: "CPU, memória, tárhely és hálózat szimulált értékei frissültek.", time: "14:29", result: "Stabil", tone: "green", source: "Preview Simulator", route: "Simulator → View Model" },
    { id: 4, category: "Jóváhagyás", title: "Providerhasználat döntésre vár", detail: "Magas kockázatú, külső adatútvonalat érintő javaslat.", time: "14:27", result: "Függőben", tone: "gold", source: "Core Policy", route: "Core → Approval Gateway" },
    { id: 5, category: "Rendszer", title: "Távoli kapcsolat nem konfigurált", detail: "A Trust és VPN réteg még nincs bekötve a Preview felületbe.", time: "14:25", result: "Ismeretlen", tone: "red", source: "Connection Monitor", route: "Remote Adapter → nincs kapcsolat" },
  ];
  const [filter, setFilter] = useState("Összes");
  const [selectedId, setSelectedId] = useState(1);
  const filtered = filter === "Összes" ? events : events.filter((event) => event.category === filter);
  const selected = events.find((event) => event.id === selectedId) ?? events[0];
  return (
    <section className="activity-view">
      <header className="activity-header glass-panel">
        <div><p className="eyebrow">ESEMÉNYNAPLÓ</p><h2>Élő aktivitás</h2><p>A Core, Agentek és adapterek eseményei egy közös, visszakövethető idővonalon.</p></div>
        <div className="activity-live"><i /> Preview eseményfolyam aktív</div>
      </header>
      <div className="activity-toolbar">
        <div role="group" aria-label="Eseményszűrő">
          {["Összes", "Core", "Agent", "Rendszer", "Jóváhagyás"].map((item) => <button className={filter === item ? "active" : ""} onClick={() => setFilter(item)} type="button" key={item}>{item}</button>)}
        </div>
        <button type="button">Napló exportálása</button>
      </div>
      <div className="activity-layout">
        <section className="activity-timeline glass-panel" aria-label="Események">
          {filtered.map((event) => (
            <button className={selectedId === event.id ? "timeline-event active" : "timeline-event"} onClick={() => setSelectedId(event.id)} type="button" key={event.id}>
              <span className={`timeline-dot timeline-${event.tone}`} />
              <span><small>{event.category} · {event.time}</small><strong>{event.title}</strong><p>{event.detail}</p></span>
              <em className={`surface-status status-${event.tone}`}>{event.result}</em>
            </button>
          ))}
        </section>
        <aside className="event-inspector glass-panel">
          <p className="eyebrow">ESEMÉNYRÉSZLETEK</p>
          <span className={`surface-status status-${selected.tone}`}>{selected.result}</span>
          <h3>{selected.title}</h3>
          <p>{selected.detail}</p>
          <dl>
            <div><dt>Időpont</dt><dd>Ma · {selected.time}</dd></div>
            <div><dt>Forrás</dt><dd>{selected.source}</dd></div>
            <div><dt>Kategória</dt><dd>{selected.category}</dd></div>
            <div><dt>Útvonal</dt><dd>{selected.route}</dd></div>
            <div><dt>Hitelesség</dt><dd>Szimulált Preview-adat</dd></div>
          </dl>
          <button type="button">Kapcsolódó nézet megnyitása</button>
        </aside>
      </div>
    </section>
  );
}

type SelfModelStatus = "LIVE" | "PREVIEW" | "VISION" | "UNKNOWN" | "RESTRICTED" | "ERROR";

function MonitorCenterView() {
  const [lastUpdate, setLastUpdate] = useState("most · szimulált");
  const [pinned, setPinned] = useState<string[]>(["CPU", "Memória"]);
  const metrics = [
    { name: "CPU", value: "28%", detail: "2,4 GHz · 8 mag", amount: 28, tone: "cyan", source: "Preview Simulator", status: "PREVIEW" },
    { name: "Memória", value: "46%", detail: "7,3 / 16 GB", amount: 46, tone: "green", source: "Preview Simulator", status: "PREVIEW" },
    { name: "Tárhely", value: "62%", detail: "620 GB / 1 TB", amount: 62, tone: "gold", source: "Preview Simulator", status: "PREVIEW" },
    { name: "Hálózat", value: "38%", detail: "↓ 312 · ↑ 285 Mbps", amount: 38, tone: "cyan", source: "Preview Simulator", status: "PREVIEW" },
  ];
  const unavailable = [
    { name: "Hőmérséklet", value: "Nem érhető el", detail: "Nincs csatlakoztatott platformérzékelő", status: "UNKNOWN" },
    { name: "Akkumulátor", value: "Ismeretlen", detail: "Az eszköztípus nincs hitelesítve", status: "UNKNOWN" },
    { name: "Folyamatlista", value: "Hozzáférés szükséges", detail: "Platformengedély és Core Policy szükséges", status: "RESTRICTED" },
    { name: "Swap", value: "Nincs adat", detail: "A Preview Simulator nem szolgáltat értéket", status: "UNKNOWN" },
  ];
  const togglePinned = (name: string) => setPinned((items) => items.includes(name) ? items.filter((item) => item !== name) : [...items, name]);
  return (
    <section className="monitor-center-view">
      <header className="monitor-center-header glass-panel">
        <div>
          <p className="eyebrow">D.9 · RENDSZERÁLLAPOT</p>
          <h2>Monitorok</h2>
          <p>Minden érték mellett látható az eredet és a frissesség. A jelenlegi számok kizárólag demonstrációs adatok.</p>
        </div>
        <div className="monitor-update">
          <span className="origin-badge origin-preview">PREVIEW</span>
          <small>Frissítve: {lastUpdate}</small>
          <button onClick={() => setLastUpdate(new Date().toLocaleTimeString("hu-HU", { hour: "2-digit", minute: "2-digit", second: "2-digit" }) + " · szimulált")} type="button">Szimulált frissítés</button>
        </div>
      </header>

      <div className="monitor-metric-grid">
        {metrics.map((metric) => (
          <article className="monitor-metric-card glass-panel" key={metric.name}>
            <header><span className={`metric-icon metric-${metric.tone}`}>◉</span><span className="origin-badge origin-preview">{metric.status}</span></header>
            <p>{metric.name}</p>
            <strong>{metric.value}</strong>
            <small>{metric.detail}</small>
            <div className="metric-track"><i className={`metric-fill metric-${metric.tone}`} style={{ width: `${metric.amount}%` }} /></div>
            <footer><span>{metric.source}</span><button className={pinned.includes(metric.name) ? "pinned" : ""} onClick={() => togglePinned(metric.name)} type="button">{pinned.includes(metric.name) ? "Widgeten" : "Widgethez adás"}</button></footer>
          </article>
        ))}
      </div>

      <div className="monitor-lower-grid">
        <section className="monitor-unavailable glass-panel">
          <div className="view-section-heading"><div><p className="eyebrow">NEM IGAZOLT ADATOK</p><h3>Hiányzó és korlátozott érzékelők</h3></div><span className="origin-badge origin-unknown">4 JELZÉS</span></div>
          <div className="unavailable-list">
            {unavailable.map((item) => (
              <article key={item.name}>
                <span className={`origin-badge origin-${item.status.toLowerCase()}`}>{item.status}</span>
                <div><strong>{item.name}</strong><small>{item.detail}</small></div>
                <em>{item.value}</em>
              </article>
            ))}
          </div>
        </section>
        <aside className="monitor-widget-preview glass-panel">
          <p className="eyebrow">LEVÁLASZTHATÓ WIDGET</p>
          <h3>Gépállapot</h3>
          <span className="origin-badge origin-preview">PREVIEW</span>
          <div>
            {metrics.filter((metric) => pinned.includes(metric.name)).map((metric) => (
              <span key={metric.name}><small>{metric.name}</small><strong>{metric.value}</strong></span>
            ))}
            {!pinned.length && <p>Nincs kiválasztott monitor.</p>}
          </div>
          <small>A valódi asztali leválasztást később a natív platformhéj végzi.</small>
        </aside>
      </div>
    </section>
  );
}

function SystemSelfModelView() {
  const systems: Array<{
    name: string;
    status: SelfModelStatus;
    value: string;
    detail: string;
    source: string;
    confidence: string;
    icon: string;
  }> = [
    { name: "Core", status: "PREVIEW", value: "Folyamatban", detail: "A felület szimulált Core-állapotot jelenít meg. Valódi Gateway-kapcsolat még nincs.", source: "Preview Simulator", confidence: "Szimulált", icon: "◎" },
    { name: "Security", status: "VISION", value: "Védelmi modell tervezve", detail: "A Security 4.7–4.8 elvek ismertek, de a Dashboard még nem kap hiteles védelmi állapotot.", source: "Vizuális specifikáció", confidence: "Tervezett", icon: "◇" },
    { name: "Workspace", status: "LIVE", value: "ALL-is-One_Project", detail: "A helyi fejlesztési munkatér elérhető ebben a Preview-környezetben.", source: "Local Preview Runtime", confidence: "Helyi UI-adat", icon: "▱" },
    { name: "AI", status: "PREVIEW", value: "Helyi szimulátor", detail: "Nincs valódi modell- vagy providerhívás. A válaszok demonstrációs tartalmak.", source: "Preview Provider Adapter", confidence: "Szimulált", icon: "✦" },
    { name: "Platform", status: "PREVIEW", value: "macOS", detail: "A platform megjelenítése ismert, de nincs élő platformadapterből hitelesített állapot.", source: "Preview konfiguráció", confidence: "Nem hitelesített", icon: "⌘" },
    { name: "Git", status: "UNKNOWN", value: "Nincs Core-adat", detail: "A Dashboard nem állíthatja, hogy a munkatér tiszta, amíg ezt hiteles adapter nem igazolja.", source: "Nincs csatlakoztatva", confidence: "Ismeretlen", icon: "⌁" },
    { name: "Context", status: "PREVIEW", value: "Helyi munkamenet", detail: "A felületi munkamenet létezik, de nem valódi Core Context objektumból származik.", source: "UI munkamenet", confidence: "Szimulált", icon: "◌" },
    { name: "Approved Actions", status: "PREVIEW", value: "2 függő javaslat", detail: "A jóváhagyások kezelhetők a felületen, de végrehajtási kérés nem indul.", source: "Approval Simulator", confidence: "Szimulált", icon: "✓" },
    { name: "Trust Network", status: "VISION", value: "Távoli kapcsolat tervezve", detail: "A hitelesített távoli kliens, Trust és VPN réteg későbbi fázis.", source: "D.15 roadmap", confidence: "Tervezett", icon: "⌁" },
    { name: "Memory", status: "VISION", value: "Helyi memória koncepció", detail: "A hosszú távú memória adatforrása és tulajdonosi szabályai még nincsenek bekötve.", source: "Self Model koncepció", confidence: "Tervezett", icon: "◫" },
  ];
  const [selectedName, setSelectedName] = useState("Core");
  const selected = systems.find((system) => system.name === selectedName) ?? systems[0];
  const statusCounts = systems.reduce<Record<SelfModelStatus, number>>((counts, system) => {
    counts[system.status] += 1;
    return counts;
  }, { LIVE: 0, PREVIEW: 0, VISION: 0, UNKNOWN: 0, RESTRICTED: 0, ERROR: 0 });
  return (
    <section className="self-model-view">
      <header className="self-model-header glass-panel">
        <div>
          <p className="eyebrow">ALL-IS-ONE SELF MODEL</p>
          <h2>Mit lát és mit tud a rendszer?</h2>
          <p>Emberileg értelmezhető rendszerkép arról, mi élő, mi szimulált, mi tervezett és mi ismeretlen.</p>
        </div>
        <div className="self-model-summary">
          <span className="origin-live"><strong>{statusCounts.LIVE}</strong> LIVE</span>
          <span className="origin-preview"><strong>{statusCounts.PREVIEW}</strong> PREVIEW</span>
          <span className="origin-vision"><strong>{statusCounts.VISION}</strong> VISION</span>
          <span className="origin-unknown"><strong>{statusCounts.UNKNOWN}</strong> UNKNOWN</span>
        </div>
      </header>

      <div className="self-model-layout">
        <section className="self-model-grid" aria-label="Rendszerterületek">
          {systems.map((system) => (
            <button className={selectedName === system.name ? "self-model-card glass-panel active" : "self-model-card glass-panel"} onClick={() => setSelectedName(system.name)} type="button" key={system.name}>
              <span className="self-model-icon">{system.icon}</span>
              <span className={`origin-badge origin-${system.status.toLowerCase()}`}>{system.status}</span>
              <strong>{system.name}</strong>
              <p>{system.value}</p>
              <small>{system.source}</small>
            </button>
          ))}
        </section>

        <aside className="self-model-inspector glass-panel">
          <div className="inspector-orbit"><span>{selected.icon}</span><i /></div>
          <span className={`origin-badge origin-${selected.status.toLowerCase()}`}>{selected.status}</span>
          <p className="eyebrow">{selected.name}</p>
          <h3>{selected.value}</h3>
          <p>{selected.detail}</p>
          <dl>
            <div><dt>Adatforrás</dt><dd>{selected.source}</dd></div>
            <div><dt>Bizonyosság</dt><dd>{selected.confidence}</dd></div>
            <div><dt>Core-kapcsolat</dt><dd>{selected.status === "LIVE" ? "Helyi UI-adat" : selected.status === "PREVIEW" ? "Simulator adapter" : "Nincs bekötve"}</dd></div>
          </dl>
          <button type="button">Kapcsolódó felület megnyitása</button>
        </aside>
      </div>

      <footer className="self-model-legend glass-panel">
        <span><i className="origin-live" />LIVE — hiteles helyi adat</span>
        <span><i className="origin-preview" />PREVIEW — működő szimuláció</span>
        <span><i className="origin-vision" />VISION — tervezett képesség</span>
        <span><i className="origin-unknown" />UNKNOWN — nincs elég adat</span>
        <span><i className="origin-restricted" />RESTRICTED — szabály korlátozza</span>
        <span><i className="origin-error" />ERROR — igazolt hiba</span>
      </footer>
    </section>
  );
}

function OwnerTrustView({ ownerName, onOwnerName }: { ownerName: string; onOwnerName: (name: string) => void }) {
  const [remoteEnabled, setRemoteEnabled] = useState(false);
  const [showRiskInfo, setShowRiskInfo] = useState(false);
  const [profileOpen, setProfileOpen] = useState(false);
  const [transferOpen, setTransferOpen] = useState(false);
  const [transferResult, setTransferResult] = useState("");
  const [qrPreviewOpen, setQrPreviewOpen] = useState(false);
  const [mobileProfileTrusted, setMobileProfileTrusted] = useState(true);
  const [newMachineApproved, setNewMachineApproved] = useState(false);
  const [onboardingOpen, setOnboardingOpen] = useState(false);
  const [onboardingStep, setOnboardingStep] = useState(0);
  const [ownerNameDraft, setOwnerNameDraft] = useState(ownerName);
  const ownerInitial = ownerName.trim().slice(0, 1).toLocaleUpperCase("hu-HU") || "G";
  const onboardingSteps = [
    {
      symbol: "⌘",
      eyebrow: "1 / 3 · HELYI TULAJDONOS",
      title: "Ez a te ALL-is-One rendszered",
      body: "Az aktuálisan feloldott macOS-felhasználót tekintjük a helyi tulajdonosnak. Ugyanezen a megbízható gépen nincs szükség külön ALL-is-One-bejelentkezésre.",
      note: "Preview: a valódi OS-azonosítást később a platformadapter igazolja.",
    },
    {
      symbol: "◉",
      eyebrow: "2 / 3 · HELYI ELSŐBBSÉG",
      title: "A személyes működés helyben marad",
      body: "A memória, a beállítások és az eszközkötés alapértelmezésben ehhez a géphez tartozik. Opcionális profiladatokat csak kényelmi és helyreállítási célból kérünk.",
      note: "Az ALL-is-One nem tárol OS-jelszót, Apple Account-jelszót vagy biometrikus adatot.",
    },
    {
      symbol: "◇",
      eyebrow: "3 / 3 · BIZTONSÁGI HATÁR",
      title: "Csak akkor kérünk megerősítést, amikor indokolt",
      body: "Normál helyi használat közvetlen marad. Új gép, tulajdonosváltás vagy magas kockázatú művelet esetén a Core külön tulajdonosi igazolást kér.",
      note: "Az új gép igazolható passkeyjel, megbízható eszközzel, mobil ALL-is-One profillal vagy helyreállítással.",
    },
  ];
  const onboarding = onboardingSteps[onboardingStep];
  return (
    <section className="owner-view">
      <header className="owner-header glass-panel">
        <div className="owner-identity">
          <span className="owner-avatar-large">{ownerInitial}</span>
          <div>
            <p className="eyebrow">TULAJDONOSI MUNKAMENET</p>
            <h2>{ownerName}</h2>
            <p>Az aktuális helyi OS-felhasználó az ALL-is-One értelmezhető tulajdonosa.</p>
          </div>
        </div>
        <div className="owner-session-state">
          <span className="origin-badge origin-preview">PREVIEW</span>
          <strong><i /> Aktív · helyi</strong>
          <small>Teendő nincs</small>
          <button onClick={() => { setOnboardingStep(0); setOnboardingOpen(true); }} type="button">Első indítás áttekintése</button>
        </div>
      </header>

      {onboardingOpen && (
        <div className="owner-onboarding-backdrop" role="presentation">
          <section aria-labelledby="owner-onboarding-title" aria-modal="true" className="owner-onboarding-dialog glass-panel" role="dialog">
            <button aria-label="Első indítás bezárása" className="owner-onboarding-close" onClick={() => setOnboardingOpen(false)} type="button">×</button>
            <div className="owner-onboarding-progress" aria-label={`${onboardingStep + 1}. lépés a 3-ból`}>
              {onboardingSteps.map((_, index) => <i className={index <= onboardingStep ? "active" : ""} key={index} />)}
            </div>
            <span className="owner-onboarding-symbol">{onboarding.symbol}</span>
            <p className="eyebrow">{onboarding.eyebrow}</p>
            <h2 id="owner-onboarding-title">{onboarding.title}</h2>
            <p>{onboarding.body}</p>
            <aside>{onboarding.note}</aside>
            <div className="owner-onboarding-actions">
              <button disabled={onboardingStep === 0} onClick={() => setOnboardingStep((value) => Math.max(0, value - 1))} type="button">Vissza</button>
              {onboardingStep < onboardingSteps.length - 1 ? (
                <button className="primary" onClick={() => setOnboardingStep((value) => value + 1)} type="button">Tovább</button>
              ) : (
                <button className="primary" onClick={() => setOnboardingOpen(false)} type="button">Értem, folytatás</button>
              )}
            </div>
            <small className="owner-onboarding-footnote">Nincs fióklétrehozás · nincs új jelszó · nincs kötelező adatmegadás</small>
          </section>
        </div>
      )}

      <div className="owner-layout">
        <section className="owner-overview glass-panel">
          <div className="view-section-heading"><div><p className="eyebrow">IDENTITÁS ÉS BIZALOM</p><h3>Tulajdonosi kapcsolat</h3></div><span className="surface-status status-green">Súrlódásmentes</span></div>
          <dl className="owner-facts">
            <div><dt>Identitás forrása</dt><dd><strong>macOS-felhasználó</strong><small>Preview konfiguráció · OS adapter még nincs bekötve</small></dd><span className="origin-badge origin-preview">PREVIEW</span></div>
            <div><dt>OS-szerepkör</dt><dd><strong>Rendszergazda</strong><small>A felület nem kér külön ALL-is-One-fiókot</small></dd><span className="origin-badge origin-preview">PREVIEW</span></div>
            <div><dt>Platformhitelesítés</dt><dd><strong>OS által kezelt</strong><small>Touch ID vagy rendszerjelszó csak indokolt esetben</small></dd><span className="origin-badge origin-vision">VISION</span></div>
            <div><dt>Tulajdonosi hozzáférés</dt><dd><strong>Aktív</strong><small>Normál használathoz nincs további belépés</small></dd><span className="origin-badge origin-preview">PREVIEW</span></div>
            <div><dt>Memória</dt><dd><strong>Helyi</strong><small>Nem kapcsolódik külön felhős identitáshoz</small></dd><span className="origin-badge origin-vision">VISION</span></div>
          </dl>
        </section>

        <aside className="owner-assurance glass-panel">
          <div className="trust-ring"><span>OS</span><i /></div>
          <p className="eyebrow">MUNKAMENET BIZONYOSSÁGA</p>
          <h3>Helyi OS-bizalom</h3>
          <p>A Preview az OS által már feloldott helyi munkamenetet tekinti a tulajdonosi kapcsolat alapjának.</p>
          <div className="assurance-meter"><span style={{ width: "72%" }} /></div>
          <small>Preview assurance · valódi értéket később a Core és a platformadapter ad</small>
        </aside>
      </div>

      <div className="owner-policy-grid">
        <section className="owner-policy-card glass-panel">
          <span className="policy-icon">✓</span>
          <div><p className="eyebrow">NORMÁL HASZNÁLAT</p><h3>Nincs újrahitelesítés</h3><p>Dashboard, helyi chat, megfigyelés és alacsony kockázatú felületi műveletek.</p></div>
          <span className="surface-status status-green">Automatikus</span>
        </section>
        <section className="owner-policy-card glass-panel">
          <span className="policy-icon policy-gold">◇</span>
          <div><p className="eyebrow">MAGAS KOCKÁZAT</p><h3>OS-megerősítés szükséges</h3><p>Érzékeny külső adatküldés, tulajdonosváltás vagy biztonsági szabály módosítása.</p></div>
          <button onClick={() => setShowRiskInfo((value) => !value)} type="button">Mikor szükséges?</button>
        </section>
      </div>

      {showRiskInfo && (
        <section className="risk-info-panel glass-panel">
          <p><strong>Az ALL-is-One nem kér platformjelszót.</strong> A megerősítést mindig az operációs rendszer natív felülete végzi.</p>
          <span>Touch ID / rendszerhitelesítés · későbbi platformadapter</span>
        </section>
      )}

      <section className="continuity-panel glass-panel">
        <div className="continuity-heading">
          <div>
            <p className="eyebrow">TULAJDONOSI FOLYTONOSSÁG</p>
            <h3>Ez a gép megbízható</h3>
            <p>Az eszközkulcs, az Owner ID és a helyi OS-munkamenet együtt biztosítja a folytonosságot.</p>
          </div>
          <span className="origin-badge origin-preview">PREVIEW</span>
        </div>
        <div className="continuity-chain">
          <span><i>G</i><strong>Owner ID</strong><small>AIO-••••-7F2A</small></span>
          <em>＋</em>
          <span><i>⌘</i><strong>Eszközkulcs</strong><small>Ehhez a géphez kötve</small></span>
          <em>＋</em>
          <span><i>✓</i><strong>OS-munkamenet</strong><small>Helyben feloldva</small></span>
          <em>＝</em>
          <span className="continuity-result"><i>●</i><strong>Folytonos bizalom</strong><small>Nincs bejelentkezés</small></span>
        </div>
      </section>

      <div className="owner-transfer-grid">
        <section className="owner-data-card glass-panel">
          <div>
            <p className="eyebrow">OPCIONÁLIS TULAJDONOSI ADATOK</p>
            <h3>Profil és helyreállítás</h3>
            <p>A megadott adatok kényelmi és helyreállítási célúak, nem helyettesítik a kriptográfiai hitelesítést.</p>
          </div>
          <button onClick={() => setProfileOpen((value) => !value)} type="button">{profileOpen ? "Bezárás" : "Adatok megadása"}</button>
          {profileOpen && (
            <form className="owner-profile-form" onSubmit={(event) => event.preventDefault()}>
              <label>Megjelenített név vagy becenév<input onChange={(event) => setOwnerNameDraft(event.target.value)} value={ownerNameDraft} type="text" /></label>
              <label>Kapcsolattartási cím<input placeholder="Opcionális" type="email" /></label>
              <label>Megbízható eszköz neve<input defaultValue="Gábor Macje" type="text" /></label>
              <label className="profile-consent"><input type="checkbox" /> Helyreállítási értesítések engedélyezése</label>
              <button onClick={() => onOwnerName(ownerNameDraft.trim() || ownerName)} type="submit">Helyi profil mentése</button>
              <small>Jelszót, biometrikus adatot vagy Apple Account-hitelesítőt nem tárolunk.</small>
            </form>
          )}
        </section>

        <section className="device-transfer-card glass-panel">
          <div>
            <p className="eyebrow">GÉPVÁLTÁS</p>
            <h3>Új eszköz tulajdonosi átkötése</h3>
            <p>Új gépen az azonos név vagy rendszergazdai szerepkör nem elegendő. Tulajdonosi igazolás szükséges.</p>
          </div>
          <button onClick={() => { setTransferOpen((value) => !value); setTransferResult(""); setQrPreviewOpen(false); }} type="button">{transferOpen ? "Bezárás" : "Gépváltás szimulálása"}</button>
          {transferOpen && (
            <div className="transfer-flow">
              <span className="origin-badge origin-vision">ÚJ ESZKÖZ · VISION</span>
              <p>Válassz tulajdonosi igazolási módot:</p>
              <button onClick={() => setTransferResult("Passkey ellenőrzés előkészítve · szimulált")} type="button"><strong>Passkey használata</strong><small>Platformhitelesítő vagy szinkronizált passkey</small></button>
              <button onClick={() => setTransferResult("Jóváhagyási kérés elküldve a megbízható eszközre · szimulált")} type="button"><strong>Megbízható eszköz jóváhagyása</strong><small>A jelenlegi gépen jelenik meg a kérés</small></button>
              <button onClick={() => { setQrPreviewOpen((value) => !value); setTransferResult(""); }} type="button"><strong>Mobil ALL-is-One profillal</strong><small>QR-belépés csak már hitelesített mobil profillal</small></button>
              {qrPreviewOpen && (
                <div className="mobile-qr-preview">
                  <div className="qr-visual" aria-label="Szimulált egyszer használatos QR-kód">
                    {Array.from({ length: 49 }, (_, index) => <i className={(index * 7 + index % 5 + Math.floor(index / 7) * 3) % 4 !== 0 ? "filled" : ""} key={index} />)}
                  </div>
                  <div>
                    <span className="origin-badge origin-vision">MOBIL PROFIL SZÜKSÉGES</span>
                    <strong>Nyisd meg a mobil ALL-is-One alkalmazást</strong>
                    <p>A QR-kód önmagában nem hitelesít. A mobilon már aktív, tulajdonoshoz kötött ALL-is-One profil hagyja jóvá az új gépet.</p>
                    <small>Egyszer használatos kérés · rövid lejárat · Preview, valódi kapcsolat nem jön létre</small>
                    <button onClick={() => setTransferResult(mobileProfileTrusted ? "Mobilprofil felismerve · tulajdonosi jóváhagyásra vár" : "Nincs aktív, hitelesített mobilprofil · QR-belépés nem használható")} type="button">Szimulált beolvasás</button>
                    {transferResult.includes("jóváhagyásra vár") && (
                      <button onClick={() => { setNewMachineApproved(true); setTransferResult("Új gép jóváhagyva · szimulált eszközkötés létrejött"); }} type="button">Jóváhagyás szimulálása mobilon</button>
                    )}
                  </div>
                </div>
              )}
              <button onClick={() => setTransferResult("Helyreállítási folyamat megnyitva · szimulált")} type="button"><strong>Helyreállítás</strong><small>Helyreállítási kulcs vagy biztonsági eszköz</small></button>
              <button onClick={() => setTransferResult("Új, különálló ALL-is-One példány választva · szimulált")} type="button"><strong>Új ALL-is-One létrehozása</strong><small>A korábbi Owner ID nem kerül átvételre</small></button>
              {transferResult && <output>{transferResult}</output>}
            </div>
          )}
        </section>
      </div>

      <section className="remote-trust-panel glass-panel">
        <div>
          <p className="eyebrow">TÁVOLI HOZZÁFÉRÉS</p>
          <h3>{remoteEnabled ? "Előkészítés alatt" : "Kikapcsolva"}</h3>
          <p>A távoli hozzáférés külön Trust Network, eszközkötés és VPN után engedélyezhető.</p>
        </div>
        <span className="origin-badge origin-vision">VISION</span>
        <label className="owner-switch">
          <input checked={remoteEnabled} onChange={(event) => setRemoteEnabled(event.target.checked)} type="checkbox" />
          <span>{remoteEnabled ? "Szimulált előkészítés" : "Kikapcsolva"}</span>
        </label>
      </section>

      <section className="trust-devices-panel glass-panel">
        <div className="view-section-heading">
          <div><p className="eyebrow">TRUST NETWORK · ESZKÖZÖK</p><h3>Tulajdonosi eszközkötések</h3></div>
          <span className="origin-badge origin-vision">VISION</span>
        </div>
        <p className="trust-devices-intro">Itt lesz látható, mely eszközök igazolhatják a tulajdonost. A Preview nem hoz létre valódi kulcsot, VPN-kapcsolatot vagy távoli hozzáférést.</p>
        <div className="trusted-device-list">
          <article>
            <span className="device-symbol">⌘</span>
            <div><strong>Gábor Macje</strong><small>Ez az eszköz · helyi OS-munkamenet</small></div>
            <span className="surface-status status-green">Megbízható</span>
            <button disabled type="button">Aktuális gép</button>
          </article>
          <article className={!mobileProfileTrusted ? "device-revoked" : ""}>
            <span className="device-symbol">▯</span>
            <div><strong>Mobil ALL-is-One profil</strong><small>{mobileProfileTrusted ? "Tulajdonosi jóváhagyásra használható" : "A kapcsolat visszavonva"}</small></div>
            <span className={`surface-status ${mobileProfileTrusted ? "status-green" : "status-red"}`}>{mobileProfileTrusted ? "Hitelesített" : "Visszavonva"}</span>
            <button onClick={() => { setMobileProfileTrusted((value) => !value); setNewMachineApproved(false); setTransferResult(""); }} type="button">{mobileProfileTrusted ? "Visszavonás" : "Preview visszaállítás"}</button>
          </article>
          {newMachineApproved && (
            <article>
              <span className="device-symbol">◇</span>
              <div><strong>Új ALL-is-One gép</strong><small>Mobilprofil által jóváhagyott · szimulált kötés</small></div>
              <span className="surface-status status-gold">Függőben</span>
              <button onClick={() => setNewMachineApproved(false)} type="button">Eltávolítás</button>
            </article>
          )}
        </div>
      </section>
    </section>
  );
}

function SettingsView({
  accent,
  density,
  fontScale,
  profile,
  features,
  onAccent,
  onDensity,
  onFontScale,
  onProfile,
  onToggleFeature,
}: {
  accent: string;
  density: string;
  fontScale: number;
  profile: UiProfile;
  features: string[];
  onAccent: (value: string) => void;
  onDensity: (value: string) => void;
  onFontScale: (value: number) => void;
  onProfile: (value: UiProfile) => void;
  onToggleFeature: (value: string) => void;
}) {
  const featureOptions = ["Gépállapot-monitor", "Gyors chat", "Agent-központ", "Fejlesztői napló"];
  return (
    <section className="settings-view" aria-labelledby="settings-title">
      <header className="settings-heading glass-panel">
        <div>
          <p className="eyebrow">SZEMÉLYRE SZABÁS</p>
          <h2 id="settings-title">Felület és funkciók</h2>
          <p>Minden módosítás azonnal megjelenik ezen a helyi Preview felületen.</p>
        </div>
        <span>Aktív profil: <strong>{profile}</strong></span>
      </header>

      <section className="settings-section glass-panel">
        <div className="settings-section-title">
          <div><p className="eyebrow">GYORS PROFILOK</p><h3>Mire használod?</h3></div>
          <p>A profil kiindulópont; utána minden részlet külön módosítható.</p>
        </div>
        <div className="profile-options">
          {(["Általános", "Gamer", "Fejlesztő"] as UiProfile[]).map((item) => (
            <button className={profile === item ? "profile-option active" : "profile-option"} onClick={() => onProfile(item)} type="button" key={item}>
              <span>{item === "Általános" ? "◎" : item === "Gamer" ? "◈" : "⌘"}</span>
              <strong>{item}</strong>
              <small>{item === "Általános" ? "Tiszta, kiegyensúlyozott felület" : item === "Gamer" ? "Erős kontraszt és élő állapotok" : "Sűrű információ és diagnosztika"}</small>
            </button>
          ))}
        </div>
      </section>

      <div className="settings-grid">
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">TIPOGRÁFIA</p><h3>Betűméret</h3></div><output>{Math.round(fontScale * 100)}%</output></div>
          <input aria-label="Betűméret" min="0.85" max="1.25" step="0.05" type="range" value={fontScale} onChange={(event) => onFontScale(Number(event.target.value))} />
          <div className="range-labels"><span>Kompakt</span><span>Nagy</span></div>
        </section>
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">SZÍNVILÁG</p><h3>Kiemelőszín</h3></div></div>
          <div className="accent-options">
            {[["#2ed7ff", "Kéklő"], ["#ffbd3c", "Aranyló"], ["#55e778", "Zöldellő"]].map(([value, label]) => (
              <button aria-pressed={accent === value} className={accent === value ? "accent-option active" : "accent-option"} onClick={() => onAccent(value)} type="button" key={value}>
                <i style={{ background: value }} />{label}
              </button>
            ))}
          </div>
        </section>
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">MEGJELENÍTÉS</p><h3>Információs sűrűség</h3></div></div>
          <div className="segmented-options">
            {["Levegős", "Normál", "Kompakt"].map((item) => (
              <button className={density === item ? "active" : ""} onClick={() => onDensity(item)} type="button" key={item}>{item}</button>
            ))}
          </div>
        </section>
        <section className="settings-section glass-panel">
          <div className="settings-section-title"><div><p className="eyebrow">MODULOK</p><h3>Funkció hozzáadása</h3></div></div>
          <div className="feature-options">
            {featureOptions.map((item) => (
              <label key={item}><span><strong>{item}</strong><small>Dashboard-modulként megjeleníthető</small></span><input checked={features.includes(item)} onChange={() => onToggleFeature(item)} type="checkbox" /></label>
            ))}
          </div>
        </section>
      </div>
    </section>
  );
}

export default function Home() {
  const [coreState, setCoreState] = useState<CoreState>("working");
  const [launchPhase, setLaunchPhase] = useState<LaunchPhase>("icon");
  const [widgetDocked, setWidgetDocked] = useState(false);
  const [widgetMenuOpen, setWidgetMenuOpen] = useState(false);
  const [widgetHidden, setWidgetHidden] = useState(false);
  const [widgetPosition, setWidgetPosition] = useState<{ x: number; y: number } | null>(null);
  const [activeNav, setActiveNav] = useState("Áttekintés");
  const [profileMenuOpen, setProfileMenuOpen] = useState(false);
  const [ownerName, setOwnerName] = useState("Gábor");
  const [message, setMessage] = useState("");
  const [sentMessages, setSentMessages] = useState<string[]>([]);
  const [uiProfile, setUiProfile] = useState<UiProfile>("Általános");
  const [fontScale, setFontScale] = useState(1);
  const [accent, setAccent] = useState("#2ed7ff");
  const [density, setDensity] = useState("Normál");
  const [features, setFeatures] = useState(["Gépállapot-monitor", "Gyors chat"]);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [preferencesReady, setPreferencesReady] = useState(false);
  const [chatProvider, setChatProvider] = useState("Helyi szimulátor");
  const [chatDataRoute, setChatDataRoute] = useState("Csak helyi");
  const dragOffset = useRef({ x: 0, y: 0 });
  const widgetWasDragged = useRef(false);

  const currentState = stateCopy[coreState];
  const simulatedPulse = useMemo(
    () => (coreState === "speaking" ? "Audio-szimuláció aktív" : "Preview mód"),
    [coreState],
  );

  useEffect(() => {
    if (launchPhase === "wordmark") {
      const portalTimer = window.setTimeout(() => setLaunchPhase("portal"), 900);
      return () => window.clearTimeout(portalTimer);
    }
    if (launchPhase === "portal") {
      const widgetTimer = window.setTimeout(() => setLaunchPhase("widget"), 1450);
      return () => window.clearTimeout(widgetTimer);
    }
  }, [launchPhase]);

  useEffect(() => {
    const updateFullscreen = () => setIsFullscreen(Boolean(document.fullscreenElement));
    document.addEventListener("fullscreenchange", updateFullscreen);
    return () => document.removeEventListener("fullscreenchange", updateFullscreen);
  }, []);

  useEffect(() => {
    try {
      const saved = window.localStorage.getItem("all-is-one-ui-preferences");
      if (saved) {
        const value = JSON.parse(saved) as {
          profile?: UiProfile;
          fontScale?: number;
          accent?: string;
          density?: string;
          features?: string[];
          ownerName?: string;
        };
        if (value.profile) setUiProfile(value.profile);
        if (value.fontScale) setFontScale(value.fontScale);
        if (value.accent) setAccent(value.accent);
        if (value.density) setDensity(value.density);
        if (Array.isArray(value.features)) setFeatures(value.features);
        if (value.ownerName) setOwnerName(value.ownerName);
      }
    } catch {
      window.localStorage.removeItem("all-is-one-ui-preferences");
    }
    setPreferencesReady(true);
  }, []);

  useEffect(() => {
    if (!preferencesReady) return;
    window.localStorage.setItem("all-is-one-ui-preferences", JSON.stringify({
      profile: uiProfile,
      fontScale,
      accent,
      density,
      features,
      ownerName,
    }));
  }, [accent, density, features, fontScale, ownerName, preferencesReady, uiProfile]);

  async function toggleFullscreen() {
    if (document.fullscreenElement) {
      await document.exitFullscreen();
    } else {
      await document.documentElement.requestFullscreen();
    }
  }

  function applyProfile(profile: UiProfile) {
    setUiProfile(profile);
    if (profile === "Általános") {
      setFontScale(1); setAccent("#2ed7ff"); setDensity("Normál");
      setFeatures(["Gépállapot-monitor", "Gyors chat"]);
    } else if (profile === "Gamer") {
      setFontScale(1.05); setAccent("#55e778"); setDensity("Levegős");
      setFeatures(["Gépállapot-monitor", "Gyors chat", "Agent-központ"]);
    } else {
      setFontScale(0.9); setAccent("#ffbd3c"); setDensity("Kompakt");
      setFeatures(["Gépállapot-monitor", "Agent-központ", "Fejlesztői napló"]);
    }
  }

  function toggleFeature(feature: string) {
    setFeatures((items) => items.includes(feature) ? items.filter((item) => item !== feature) : [...items, feature]);
  }

  function submitMessage() {
    const trimmed = message.trim();
    if (!trimmed) return;
    setSentMessages((items) => [...items, trimmed]);
    setMessage("");
  }

  function submitSuggestedMessage(text: string) {
    const trimmed = text.trim();
    if (!trimmed) return;
    setSentMessages((items) => [...items, trimmed]);
    setMessage("");
  }

  function startWidgetDrag(event: ReactPointerEvent<HTMLButtonElement>) {
    const widget = event.currentTarget.parentElement;
    if (!widget || widgetDocked) return;
    const rect = widget.getBoundingClientRect();
    dragOffset.current = { x: event.clientX - rect.left, y: event.clientY - rect.top };
    widgetWasDragged.current = false;
    event.currentTarget.setPointerCapture(event.pointerId);
  }

  function moveWidget(event: ReactPointerEvent<HTMLButtonElement>) {
    if (!event.currentTarget.hasPointerCapture(event.pointerId) || widgetDocked) return;
    widgetWasDragged.current = true;
    const width = event.currentTarget.parentElement?.offsetWidth ?? 420;
    const height = event.currentTarget.parentElement?.offsetHeight ?? 420;
    setWidgetPosition({
      x: Math.max(12, Math.min(window.innerWidth - width - 12, event.clientX - dragOffset.current.x)),
      y: Math.max(38, Math.min(window.innerHeight - height - 12, event.clientY - dragOffset.current.y)),
    });
  }

  return (
    <>
      {launchPhase !== "complete" && (
        <section className={`launch-screen phase-${launchPhase}`} aria-label="ALL-is-One indítása">
          <div className="launch-stars" aria-hidden="true" />
          <div className="desktop-simulation" aria-hidden="true">
            <div className="desktop-menubar">
              <span className="apple-mark">●</span>
              <strong>Finder</strong>
              <span>Fájl</span>
              <span>Szerkesztés</span>
              <span>Nézet</span>
              <time>13:56</time>
            </div>
            <div className="desktop-folders">
              <span><i>▱</i>Projektek</span>
              <span><i>▱</i>Dokumentumok</span>
            </div>
            <div className="desktop-dock">
              <i />
              <i />
              <i />
              <i />
              <i />
            </div>
          </div>
          <button
            className="launch-icon-button"
            aria-label="ALL-is-One megnyitása"
            onClick={() => setLaunchPhase("wordmark")}
            type="button"
          >
            <img src="/all-is-one-icon.png" alt="" />
            <span className="launch-ring" aria-hidden="true" />
            <span className="desktop-icon-label">ALL-is-One</span>
          </button>
          <div className="launch-wordmark" aria-label="ALL is One">
            <span className="launch-all">ALL</span>
            <span className="launch-is">is</span>
            <span className="launch-one">
              <i className="portal-o">
                O
                <b className="portal-earth" aria-hidden="true">
                  <em />
                </b>
              </i>
              ne
            </span>
          </div>
          <p className="launch-hint">
            {launchPhase === "icon"
              ? "Kattints az ikonra"
              : launchPhase === "widget"
                ? "Kattints a Földre a Dashboard megnyitásához"
                : "A helyi vizuális rendszer indul"}
          </p>
          {launchPhase !== "icon" && launchPhase !== "widget" && (
            <button className="skip-launch" onClick={() => setLaunchPhase("complete")} type="button">
              Átugrás
            </button>
          )}
          {launchPhase === "widget" && (
            <>
            {widgetHidden && (
              <button
                className="widget-reveal"
                onClick={() => setWidgetHidden(false)}
                type="button"
              >
                ALL-is-One megjelenítése
              </button>
            )}
            <div
              className={`${widgetDocked ? "floating-widget widget-docked" : "floating-widget"}${widgetHidden ? " widget-hidden" : ""}`}
              style={widgetPosition && !widgetDocked ? { left: widgetPosition.x, top: widgetPosition.y, right: "auto", transform: "none" } : undefined}
            >
              <button
                className="widget-drag-handle"
                aria-label="Widget áthelyezése"
                onPointerDown={startWidgetDrag}
                onPointerMove={moveWidget}
                onPointerUp={(event) => event.currentTarget.releasePointerCapture(event.pointerId)}
                type="button"
              >
                <span aria-hidden="true">✥</span>
              </button>
              <button
                className="widget-menu-toggle"
                aria-label={widgetMenuOpen ? "Widget menü bezárása" : "Widget menü megnyitása"}
                aria-expanded={widgetMenuOpen}
                onClick={() => {
                  setWidgetMenuOpen((value) => !value);
                }}
                type="button"
              >
                <span aria-hidden="true">•••</span>
              </button>
              <button
                className="widget-core"
                aria-label="Dashboard megnyitása"
                onClick={() => {
                  if (!widgetWasDragged.current) setLaunchPhase("complete");
                  widgetWasDragged.current = false;
                }}
                type="button"
              >
                <span className="widget-earth">
                  <i className="widget-land land-a" />
                  <i className="widget-land land-b" />
                  <i className="widget-node widget-node-a" />
                  <i className="widget-node widget-node-b" />
                </span>
                <span className="widget-orbit">
                  <i />
                  <i />
                  <i />
                </span>
                <span className="widget-status">Dashboard</span>
              </button>
              <div className={widgetMenuOpen ? "widget-menu menu-open" : "widget-menu"} aria-label="Widget gyorsmenü">
                <button
                  onClick={() => {
                    setWidgetHidden(true);
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>—</span>
                  Elrejtés
                </button>
                <button
                  onClick={() => {
                    setWidgetDocked(true);
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>⌁</span>
                  Tálcára rakás
                </button>
                <button
                  onClick={() => {
                    setCoreState("idle");
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>Ⅱ</span>
                  Szüneteltetés
                </button>
                <button
                  onClick={() => {
                    setCoreState("idle");
                    setWidgetDocked(true);
                    setWidgetMenuOpen(false);
                  }}
                  type="button"
                >
                  <span>☾</span>
                  Alvó mód
                </button>
                <button
                  className="power-stop"
                  onClick={() => {
                    setWidgetDocked(false);
                    setWidgetHidden(false);
                    setWidgetMenuOpen(false);
                    setWidgetPosition(null);
                    setLaunchPhase("icon");
                  }}
                  type="button"
                >
                  <span>⏻</span>
                  Kikapcsolás
                </button>
              </div>
            </div>
            </>
          )}
        </section>
      )}
      <main
        className={`dashboard density-${density.toLowerCase()} state-${coreState} ${launchPhase === "complete" || launchPhase === "widget" ? "dashboard-visible" : ""}`}
        style={{ "--ui-accent": accent, "--ui-font-scale": fontScale } as CSSProperties}
      >
      <div className="ambient-grid" aria-hidden="true" />
      <aside className="sidebar">
        <button
          className="brand brand-button"
          aria-label="Indítási animáció újrajátszása"
          onClick={() => {
            setWidgetDocked(false);
            setWidgetHidden(false);
            setWidgetMenuOpen(false);
            setWidgetPosition(null);
            setLaunchPhase("icon");
          }}
          type="button"
        >
          <span className="brand-all">ALL</span>
          <span className="brand-is">is</span>
          <span className="brand-one">One</span>
        </button>
        <div className="preview-pill">
          <span className="preview-dot" />
          Vizuális Preview
        </div>
        <nav aria-label="Fő navigáció">
          {navItems.map(([label, icon, status]) => (
            <button
              className={activeNav === label ? "nav-item active" : "nav-item"}
              key={label}
              onClick={() => setActiveNav(label)}
              title={`${label} · ${status === "LOCAL" ? "helyi felületi beállítás" : status === "PREVIEW" ? "szimulált Preview" : "tervezett képesség"}`}
              type="button"
            >
              <span className="nav-icon">{icon}</span>
              <span>{label}</span>
              <span aria-label={status} className={`nav-origin nav-origin-${status.toLowerCase()}`}>{status === "PREVIEW" ? "P" : status === "VISION" ? "V" : "L"}</span>
            </button>
          ))}
        </nav>
        {features.includes("Gépállapot-monitor") && (
        <section className="monitor-card" aria-labelledby="machine-title">
          <div className="section-heading">
            <div>
              <p className="eyebrow">HELYI RENDSZER</p>
              <h2 id="machine-title">A gép állapota</h2>
            </div>
            <span className="healthy-dot" title="Egészséges" />
          </div>
          <div className="monitor-list">
            {monitors.map(([label, value, amount, detail]) => (
              <div className="monitor" key={label}>
                <div className="monitor-label">
                  <span>{label}</span>
                  <strong>{value}</strong>
                </div>
                <div className="meter">
                  <span style={{ width: `${amount}%` }} />
                </div>
                <small>{detail}</small>
              </div>
            ))}
          </div>
        </section>
        )}
      </aside>

      <section className="workspace">
        <header className="topbar">
          <div>
            <p className="eyebrow topbar-context">
              <span>ALL-IS-ONE / {activeNav.toUpperCase()}</span>
              <span className={`context-origin context-origin-${(activeNav === "Tulajdonos" ? "PREVIEW" : surfaceStatus[activeNav] ?? "PREVIEW").toLowerCase()}`}>
                {activeNav === "Tulajdonos" ? "PREVIEW · személyes tér" : surfaceStatus[activeNav] === "VISION" ? "VISION · tervezett felület" : surfaceStatus[activeNav] === "LOCAL" ? "LOCAL · helyi beállítás" : "PREVIEW · szimulált adatok"}
              </span>
            </p>
            <h1>{activeNav === "Áttekintés" ? "Dashboard" : activeNav}</h1>
          </div>
          <div className="topbar-status">
            <button
              className="collapse-to-widget"
              aria-label="Dashboard visszazárása widget nézetbe"
              onClick={() => {
                setWidgetDocked(false);
                setWidgetHidden(false);
                setWidgetMenuOpen(false);
                setLaunchPhase("widget");
              }}
              type="button"
            >
              <span className="collapse-orbit" aria-hidden="true"><i /></span>
              Widget nézet
            </button>
            <div className="window-controls" role="group" aria-label="Ablakkezelés">
              <button
                aria-label="Tálcára helyezés"
                title="Tálcára helyezés"
                onClick={() => {
                  setWidgetDocked(true);
                  setWidgetHidden(false);
                  setWidgetMenuOpen(false);
                  setLaunchPhase("widget");
                }}
                type="button"
              >
                <span aria-hidden="true">—</span>
              </button>
              <button
                aria-label={isFullscreen ? "Vissza ablakos módba" : "Teljes képernyős mód"}
                title={isFullscreen ? "Ablakos mód" : "Teljes képernyő"}
                onClick={toggleFullscreen}
                type="button"
              >
                <span aria-hidden="true">{isFullscreen ? "❐" : "□"}</span>
              </button>
              <button
                className="window-close"
                aria-label="Kilépés az ALL-is-One felületből"
                title="Kilépés"
                onClick={async () => {
                  if (document.fullscreenElement) await document.exitFullscreen();
                  setWidgetDocked(false);
                  setWidgetHidden(false);
                  setWidgetMenuOpen(false);
                  setWidgetPosition(null);
                  setLaunchPhase("icon");
                }}
                type="button"
              >
                <span aria-hidden="true">×</span>
              </button>
            </div>
            <span className="simulated-badge">{simulatedPulse}</span>
            <span className="online"><i /> Online</span>
            <button className="round-button" aria-label="Értesítések" type="button">
              ◇
              <span className="notification-count">2</span>
            </button>
            <div className="profile-menu-wrap">
              <button
                aria-expanded={profileMenuOpen}
                aria-haspopup="menu"
                className={`avatar ${activeNav === "Tulajdonos" ? "active" : ""}`}
                aria-label="Fiók és tulajdonosi beállítások"
                onClick={() => setProfileMenuOpen((value) => !value)}
                type="button"
              >
                <span className="avatar-initial">{ownerName.trim().slice(0, 1).toLocaleUpperCase("hu-HU") || "G"}</span>
                <span className="avatar-name">{ownerName}</span>
              </button>
              {profileMenuOpen && (
                <div className="profile-menu glass-panel" role="menu">
                  <header>
                    <span className="owner-avatar-mini">{ownerName.trim().slice(0, 1).toLocaleUpperCase("hu-HU") || "G"}</span>
                    <div><strong>{ownerName}</strong><small>Helyi tulajdonos · Preview</small></div>
                  </header>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>◎</i><span><strong>Tulajdonosi központ</strong><small>Identitás, munkamenet és bizalom</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>G</i><span><strong>Személyes profil</strong><small>Opcionális adatok és helyreállítás</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>◇</i><span><strong>Eszközök és belépés</strong><small>Mobilprofil, QR és gépváltás</small></span></button>
                  <button onClick={() => { setActiveNav("Tulajdonos"); setProfileMenuOpen(false); }} role="menuitem" type="button"><i>⌘</i><span><strong>Biztonság és munkamenet</strong><small>OS-bizalom és megerősítések</small></span></button>
                  <footer><span><i /> Aktív · ezen a gépen</span><span className="origin-badge origin-preview">PREVIEW</span></footer>
                </div>
              )}
            </div>
          </div>
        </header>

        {activeNav === "Áttekintés" ? (
        <div className={features.includes("Gyors chat") ? "content-grid" : "content-grid content-grid-no-chat"}>
          <section className="core-panel glass-panel" aria-labelledby="core-title">
            <div className="core-panel-heading">
              <div>
                <p className="eyebrow">KÖZPONTI ÁLLAPOTMAG</p>
                <h2 id="core-title">{currentState.label}</h2>
                <p>{currentState.detail}</p>
              </div>
              <div className="verified-state">
                <span>✓</span>
                Szimulált állapot
              </div>
            </div>

            <div className="orbital-stage" aria-label={`${currentState.label} vizualizáció`}>
              <CinematicEarthVisual state={coreState} />
              <div className="core-readout">
                <span className="readout-dot" />
                CORE
              </div>
            </div>

            <div className="state-switcher" role="group" aria-label="Preview állapot">
              {(["idle", "working", "speaking"] as CoreState[]).map((state) => (
                <button
                  className={coreState === state ? "state-button active" : "state-button"}
                  key={state}
                  onClick={() => setCoreState(state)}
                  type="button"
                >
                  <span className={`state-symbol symbol-${state}`} />
                  {stateCopy[state].label}
                </button>
              ))}
            </div>
          </section>

          {features.includes("Gyors chat") && (
          <aside className="chat-panel glass-panel" aria-labelledby="chat-title">
            <div className="section-heading chat-heading">
              <div>
                <p className="eyebrow">HELYI MUNKAMENET</p>
                <h2 id="chat-title">Beszélgetés</h2>
              </div>
              <span className="model-pill">Helyi · Preview</span>
            </div>
            <div className="conversation" aria-live="polite">
              <div className="message user-message">
                <p>Mi történik most?</p>
                <small>14:31</small>
              </div>
              <div className="message assistant-message">
                <span className="assistant-mark">◉</span>
                <div>
                  <p>A rendszer stabil. Figyelem a folyamatokat és készen állok.</p>
                  <small>ALL-is-One · szimulált válasz</small>
                </div>
              </div>
              {sentMessages.map((item, index) => (
                <div className="message user-message" key={`${item}-${index}`}>
                  <p>{item}</p>
                  <small>most · Preview</small>
                </div>
              ))}
            </div>
            <div className="composer">
              <button aria-label="Mikrofon" type="button">⌁</button>
              <input
                aria-label="Üzenet"
                onChange={(event) => setMessage(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === "Enter") submitMessage();
                }}
                placeholder="Kérdezz vagy adj utasítást…"
                value={message}
              />
              <button className="send-button" aria-label="Küldés" onClick={submitMessage} type="button">
                ↑
              </button>
            </div>
          </aside>
          )}

          <section className="status-strip">
            <article className="metric-card glass-panel">
              <p className="eyebrow">AUTONÓMIA</p>
              <div className="ring-meter"><strong>62%</strong></div>
              <p>Közepes szint</p>
              <small>Biztonságos működés</small>
            </article>
            <article className="metric-card glass-panel">
              <p className="eyebrow">JÓVÁHAGYÁSRA VÁR</p>
              <strong className="large-number">2</strong>
              <p>műveleti javaslat</p>
              <button type="button">Megtekintés</button>
            </article>
            {features.includes("Agent-központ") && (
            <article className="metric-card glass-panel integration-card">
              <p className="eyebrow">AGENT-KÖZPONT</p>
              <div className="connection-row">
                <span><i /> Core</span>
                <span><i /> Visual</span>
                <span><i /> System</span>
              </div>
              <small>3 szimulált Agent elérhető</small>
            </article>
            )}
            {features.includes("Fejlesztői napló") && (
            <article className="activity-card glass-panel">
              <div className="section-heading">
                <div>
                  <p className="eyebrow">FEJLESZTŐI NAPLÓ</p>
                  <h2>Gateway események</h2>
                </div>
                <button type="button">Összes</button>
              </div>
              <ul>
                <li><i className="event-blue" /><span><strong>view.state.changed</strong><small>working → preview</small></span><time>14:31</time></li>
                <li><i className="event-gold" /><span><strong>gateway.intent.ready</strong><small>Szimulált kérés előkészítve</small></span><time>14:30</time></li>
                <li><i className="event-green" /><span><strong>adapter.health.ok</strong><small>Preview adapter elérhető</small></span><time>14:29</time></li>
              </ul>
            </article>
            )}
          </section>
        </div>
        ) : activeNav === "Beszélgetés" ? (
          <ChatView
            dataRoute={chatDataRoute}
            message={message}
            messages={sentMessages}
            onDataRoute={setChatDataRoute}
            onMessage={setMessage}
            onProvider={setChatProvider}
            onSend={submitMessage}
            onSendSuggestion={submitSuggestedMessage}
            provider={chatProvider}
          />
        ) : activeNav === "Rendszerkép" ? (
          <SystemSelfModelView />
        ) : activeNav === "Monitorok" ? (
          <MonitorCenterView />
        ) : activeNav === "Tulajdonos" ? (
          <OwnerTrustView ownerName={ownerName} onOwnerName={setOwnerName} />
        ) : activeNav === "Aktivitás" ? (
          <ActivityView />
        ) : activeNav === "Képességek" ? (
          <CapabilitiesView />
        ) : activeNav === "Integrációk" ? (
          <IntegrationsView />
        ) : activeNav === "Engedélyek" ? (
          <PermissionsView />
        ) : activeNav === "Beállítások" ? (
          <SettingsView
            accent={accent}
            density={density}
            features={features}
            fontScale={fontScale}
            onAccent={setAccent}
            onDensity={setDensity}
            onFontScale={setFontScale}
            onProfile={applyProfile}
            onToggleFeature={toggleFeature}
            profile={uiProfile}
          />
        ) : (
          <SurfaceView name={activeNav} />
        )}
      </section>
      </main>
    </>
  );
}
