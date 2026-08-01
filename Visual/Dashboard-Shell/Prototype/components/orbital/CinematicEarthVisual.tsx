"use client";

import { useEffect, useRef, useState } from "react";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import {
  orbitalEntities,
  orbitalModelCameraTilts,
  orbitalModelPaths,
  orbitalModelPlacements,
  orbitalSpinSpeeds,
  showOrbitalFleet,
  showOrbitalShuttles,
  shuttleLongitudinalSpinSpeeds,
  threeWingCameraTilts,
} from "../../config/orbital-layout";

type CoreState = "idle" | "working" | "speaking";
type OrbitalCalibration = {
  satelliteRotations: number[][];
  shuttlePositions: number[][];
  shuttleRotations: number[][];
};

const defaultOrbitalCalibration: OrbitalCalibration = {
  satelliteRotations: Array.from({ length: 7 }, () => [0, 0, 0]),
  shuttlePositions: [[-2.12, 1.48, 0.45], [3.05, 0.95, 0.8]],
  shuttleRotations: [[0, 0, 0], [0, 0, 0]],
};

export function CinematicEarthVisual({
  state,
  orbitalScale = false,
  securityLocked = false,
  widgetScale = false,
  onAnchorLayout,
}: {
  state: CoreState;
  orbitalScale?: boolean;
  securityLocked?: boolean;
  widgetScale?: boolean;
  onAnchorLayout?: (anchors: Record<string, { x: number; y: number }>) => void;
}) {
  const mountRef = useRef<HTMLDivElement>(null);
  const [calibrationOpen, setCalibrationOpen] = useState(false);
  const [calibrationLocked, setCalibrationLocked] = useState(true);
  const [calibrationTarget, setCalibrationTarget] = useState(0);
  const [calibration, setCalibration] = useState<OrbitalCalibration>(defaultOrbitalCalibration);
  const [calibrationLoaded, setCalibrationLoaded] = useState(false);
  const calibrationRef = useRef(calibration);
  const lockedCalibrationRef = useRef<OrbitalCalibration>(defaultOrbitalCalibration);

  useEffect(() => {
    if (!orbitalScale) return;
    const saved = window.localStorage.getItem("all-is-one-orbital-calibration");
    if (saved) {
      try {
        const parsed = JSON.parse(saved) as OrbitalCalibration;
        // Hydrate the explicitly stored local calibration after the client mounts.
        // eslint-disable-next-line react-hooks/set-state-in-effect
        setCalibration(parsed);
        const fixed = structuredClone(parsed);
        lockedCalibrationRef.current = fixed;
        window.localStorage.setItem("all-is-one-orbital-calibration-fixed", JSON.stringify(fixed));
        window.localStorage.setItem("all-is-one-orbital-calibration-locked", "true");
        setCalibrationLocked(true);
      } catch {
        window.localStorage.removeItem("all-is-one-orbital-calibration");
      }
    }
    setCalibrationLoaded(true);
  }, [orbitalScale]);

  useEffect(() => {
    calibrationRef.current = calibration;
    if (orbitalScale && calibrationLoaded) {
      window.localStorage.setItem("all-is-one-orbital-calibration", JSON.stringify(calibration));
      window.localStorage.setItem("all-is-one-orbital-calibration-locked", calibrationLocked ? "true" : "false");
    }
  }, [calibration, calibrationLoaded, calibrationLocked, orbitalScale]);

  useEffect(() => {
    if (
      !orbitalScale
      || !calibrationLoaded
      || window.localStorage.getItem("aio-atlantis-camera-recovery-v2")
    ) return;
    // One-time migration of the earlier Atlantis camera calibration.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setCalibration((current) => ({
      ...current,
      shuttlePositions: [
        [...current.shuttlePositions[0]],
        [3.05, 0.95, 0.8],
      ],
    }));
    window.localStorage.setItem("aio-atlantis-camera-recovery-v2", "done");
  }, [calibrationLoaded, orbitalScale]);

  const updateCalibrationValue = (axis: number, value: number) => {
    setCalibration((current) => {
      const next = {
        satelliteRotations: current.satelliteRotations.map((entry) => [...entry]),
        shuttlePositions: current.shuttlePositions.map((entry) => [...entry]),
        shuttleRotations: current.shuttleRotations.map((entry) => [...entry]),
      };
      if (calibrationTarget < 7) next.satelliteRotations[calibrationTarget][axis] = value;
      else if (axis < 3) next.shuttlePositions[calibrationTarget - 7][axis] = value;
      else next.shuttleRotations[calibrationTarget - 7][axis - 3] = value;
      return next;
    });
  };

  const toggleCalibrationLock = () => {
    if (calibrationLocked) {
      setCalibrationLocked(false);
      return;
    }
    const fixed = structuredClone(calibration);
    lockedCalibrationRef.current = fixed;
    window.localStorage.setItem("all-is-one-orbital-calibration-fixed", JSON.stringify(fixed));
    setCalibrationLocked(true);
  };

  useEffect(() => {
    const mount = mountRef.current;
    if (!mount) return;
    if (orbitalScale && !calibrationLoaded) return;
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 100);
    // The orbital dashboard needs breathing room for the Moon and system
    // satellites. 1.5× camera distance renders the Earth at 2/3 of the
    // previous apparent diameter without altering the accepted Earth asset.
    camera.position.set(0, 0.04, orbitalScale ? 10.125 : widgetScale ? 8.55 : 6.75);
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
    const moonSurfaceMap = textureLoader.load("/models/orbital/moon/moon-surface-aio-360-v1.png");
    moonSurfaceMap.colorSpace = THREE.SRGBColorSpace;
    moonSurfaceMap.wrapS = THREE.RepeatWrapping;

    const globeGroup = new THREE.Group();
    globeGroup.rotation.z = -0.09;
    if (orbitalScale) globeGroup.scale.setScalar(0.8);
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
    if (orbitalScale) atmosphere.scale.setScalar(0.8);
    scene.add(atmosphere);

    const gltfLoader = new GLTFLoader();
    const loadedOrbitalModels: THREE.Group[] = [];
    const satelliteGroups: THREE.Group[] = [];
    const eventShuttles: Array<{ group: THREE.Group; modelRoot: THREE.Group; direction: "inbound" | "outbound"; phase: number }> = [];

    const normalizeModel = (model: THREE.Object3D, targetSize: number) => {
      const bounds = new THREE.Box3().setFromObject(model);
      const size = bounds.getSize(new THREE.Vector3());
      const maximum = Math.max(size.x, size.y, size.z) || 1;
      model.scale.multiplyScalar(targetSize / maximum);
      const normalizedBounds = new THREE.Box3().setFromObject(model);
      const center = normalizedBounds.getCenter(new THREE.Vector3());
      model.position.sub(center);
    };

    const applyAllIsOneStyle = (model: THREE.Object3D, moon = false) => {
      model.traverse((object) => {
        const mesh = object as THREE.Mesh;
        if (!mesh.isMesh) return;
        if (moon) {
          mesh.material = new THREE.ShaderMaterial({
              uniforms: {
                map: { value: moonSurfaceMap },
                lightDirection: { value: new THREE.Vector3(-0.55, 0.7, 0.62).normalize() },
              },
              vertexShader: `
                varying vec2 vUv;
                varying vec3 vNormalView;
                varying vec3 vWorldNormal;
                varying vec3 vPosition;
                void main() {
                  vUv = uv;
                  vPosition = position;
                  vWorldNormal = normalize(mat3(modelMatrix) * normal);
                  vNormalView = normalize(normalMatrix * normal);
                  gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
                }
              `,
              fragmentShader: `
                uniform sampler2D map;
                uniform vec3 lightDirection;
                varying vec2 vUv;
                varying vec3 vNormalView;
                varying vec3 vWorldNormal;
                varying vec3 vPosition;

                void main() {
                  float sunlight = max(dot(normalize(vWorldNormal), lightDirection), 0.0);
                  float rim = pow(1.0 - abs(vNormalView.z), 3.1);
                  vec3 source = texture2D(map, vUv).rgb;
                  float lunar = dot(source, vec3(0.299, 0.587, 0.114));
                  vec3 color = vec3(lunar) * (0.58 + sunlight * 0.66);
                  color = mix(vec3(0.014), color, 0.9);
                  color += rim * vec3(0.48) * 0.13;

                  gl_FragColor = vec4(color, 1.0);
                }
              `,
            });
        } else {
          const sourceMaterials = Array.isArray(mesh.material) ? mesh.material : [mesh.material];
          const visibleMaterials = sourceMaterials.map((sourceMaterial) => {
            const material = sourceMaterial.clone();
            material.side = THREE.DoubleSide;
            material.transparent = false;
            material.opacity = 1;
            material.depthWrite = true;
            material.needsUpdate = true;
            return material;
          });
          mesh.material = Array.isArray(mesh.material) ? visibleMaterials : visibleMaterials[0];
        }
        mesh.castShadow = false;
        mesh.receiveShadow = false;
      });
    };

    const addMoonSystemStyle = (parent: THREE.Group) => {
      parent.add(new THREE.LineSegments(
        new THREE.WireframeGeometry(new THREE.SphereGeometry(0.425, 34, 22)),
        new THREE.LineBasicMaterial({
          color: 0xb7c0c2,
          transparent: true,
          opacity: 0.19,
        }),
      ));

      const nodePositions: number[] = [];
      const nodeColors: number[] = [];
      for (let index = 0; index < 38; index += 1) {
        const phi = Math.acos(-1 + (2 * index) / 38);
        const theta = Math.sqrt(38 * Math.PI) * phi;
        const radius = 0.438;
        nodePositions.push(
          radius * Math.cos(theta) * Math.sin(phi),
          radius * Math.sin(theta) * Math.sin(phi),
          radius * Math.cos(phi),
        );
        const brightness = index % 9 === 0 ? 0.98 : index % 4 === 0 ? 0.72 : 0.48;
        nodeColors.push(brightness, brightness, brightness);
      }
      const nodeGeometry = new THREE.BufferGeometry();
      nodeGeometry.setAttribute("position", new THREE.Float32BufferAttribute(nodePositions, 3));
      nodeGeometry.setAttribute("color", new THREE.Float32BufferAttribute(nodeColors, 3));
      parent.add(new THREE.Points(
        nodeGeometry,
        new THREE.PointsMaterial({
          size: 0.01,
          vertexColors: true,
          transparent: true,
          opacity: 0.9,
          blending: THREE.AdditiveBlending,
          depthWrite: false,
        }),
      ));

      const halo = new THREE.Mesh(
        new THREE.SphereGeometry(0.455, 40, 28),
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
              float rim = pow(0.74 - dot(vNormalView, vec3(0.0, 0.0, 1.0)), 2.4);
              gl_FragColor = vec4(0.38, 0.44, 0.46, 1.0) * rim * 0.24;
            }
          `,
        }),
      );
      parent.add(halo);
    };

    const loadStyledModel = (
      path: string,
      parent: THREE.Group,
      targetSize: number,
      moon = false,
      onReady?: (model: THREE.Object3D) => void,
    ) => {
      gltfLoader.load(path, (gltf) => {
        if (!mount.isConnected) return;
        const model = gltf.scene;
        normalizeModel(model, targetSize);
        applyAllIsOneStyle(model, moon);
        parent.add(model);
        onReady?.(model);
      });
    };

    const moonGroup = new THREE.Group();
    if (orbitalScale) {
      moonGroup.position.set(3.45, 1.92, -0.72);
      moonGroup.rotation.set(-0.12, 0.35, 0.08);
      scene.add(moonGroup);
      loadedOrbitalModels.push(moonGroup);
      loadStyledModel("/models/orbital/moon/moon.glb", moonGroup, 0.82, true, () => {
        addMoonSystemStyle(moonGroup);
      });

      // Stable pseudo-random sequence: every available satellite appears
      // before a model is reused, without reshuffling on React state changes.
      if (showOrbitalFleet) {
        const stableModelOrder = [1, 0, 2, 0, 1, 2, 0];
        orbitalModelPlacements.forEach((placement, index) => {
          const group = new THREE.Group();
          group.position.set(placement[0], placement[1], placement[2]);
          scene.add(group);
          satelliteGroups.push(group);
          loadedOrbitalModels.push(group);
          const onSatelliteReady = (model: THREE.Object3D) => {
              const modelType = stableModelOrder[index];
              let faceNormal: THREE.Vector3;
              if (modelType === 1) {
                // Two-wing model: already approved in this authored view.
                faceNormal = new THREE.Vector3(0, 0, 1);
              } else if (modelType === 0) {
                // Three-wing model: its broad coloured plane follows the
                // thinnest model extent (unlike the other two assets).
                const bounds = new THREE.Box3().setFromObject(model);
                const size = bounds.getSize(new THREE.Vector3());
                faceNormal = size.x <= size.y && size.x <= size.z
                  ? new THREE.Vector3(1, 0, 0)
                  : size.y <= size.z
                    ? new THREE.Vector3(0, 1, 0)
                    : new THREE.Vector3(0, 0, 1);
              } else {
                // ISS replacement model: start from its authored XZ display
                // plane; it remains fully adjustable in calibration mode.
                faceNormal = new THREE.Vector3(0, 1, 0);
              }
              const cameraDirection = camera.position.clone().sub(group.position).normalize();
              const faceCamera = new THREE.Quaternion().setFromUnitVectors(faceNormal, cameraDirection);
              const cameraTilt = modelType === 0
                ? threeWingCameraTilts[index]
                : orbitalModelCameraTilts[index];
              const cameraRoll = new THREE.Quaternion().setFromAxisAngle(
                cameraDirection,
                THREE.MathUtils.degToRad(cameraTilt),
              );
              group.quaternion.copy(cameraRoll.multiply(faceCamera));
              group.userData.presentationQuaternion = group.quaternion.clone();
              group.userData.modelType = modelType;
              group.userData.antennaAxis = faceNormal.clone();
          };
          loadStyledModel(
            orbitalModelPaths[stableModelOrder[index]],
            group,
            index === 1 ? 0.68 : 0.58,
            false,
            onSatelliteReady,
          );
        });
      }

      const createEventShuttle = (
        direction: "inbound" | "outbound",
        paths: string[],
        phase: number,
      ) => {
        const group = new THREE.Group();
        const modelRoot = new THREE.Group();
        group.add(modelRoot);
        scene.add(group);
        loadedOrbitalModels.push(group);
        eventShuttles.push({ group, modelRoot, direction, phase });
        if (direction === "inbound") {
          loadStyledModel(paths[0], modelRoot, 0.43, false);
        } else {
          let loadedParts = 0;
          paths.forEach((path) => {
            gltfLoader.load(path, (gltf) => {
              if (!mount.isConnected) return;
              applyAllIsOneStyle(gltf.scene, false);
              modelRoot.add(gltf.scene);
              loadedParts += 1;
              if (loadedParts === paths.length) {
                normalizeModel(modelRoot, 0.5);
              }
            });
          });
        }
      };
      if (showOrbitalShuttles) {
        createEventShuttle("inbound", ["/models/orbital/shuttles/inbound-discovery.glb"], 0.08);
        createEventShuttle("outbound", ["/models/orbital/shuttles/outbound-atlantis.glb"], 0.56);
      }
    }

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
    if (orbitalScale) ringCarrier.scale.setScalar(0.8);
    ringCarrier.add(ringPlane);
    scene.add(ringCarrier);
    const ribbonMaterial = new THREE.ShaderMaterial({
      uniforms: {
        map: { value: ringSurfaceMap },
        securityLock: { value: securityLocked ? 1 : 0 },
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
        uniform float securityLock;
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
          vec3 lockedTone = vec3(1.0, 0.075, 0.012);
          color = mix(color, color * vec3(1.05, 0.24, 0.08) + lockedTone * 0.38, securityLock);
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
    const fillLight = new THREE.DirectionalLight(0xe5f7fa, 1.65);
    fillLight.position.set(4, -2, -4);
    scene.add(fillLight);
    scene.add(new THREE.HemisphereLight(0xdff8ff, 0x172329, 0.72));
    const goldLight = new THREE.PointLight(0xffa51e, 24, 10);
    goldLight.position.set(2.5, -1, 2.5);
    scene.add(goldLight);

    const projectAnchorLayout = () => {
      if (!orbitalScale || !onAnchorLayout) return;
      scene.updateMatrixWorld(true);
      camera.updateMatrixWorld(true);
      const projectedCore = globeGroup.getWorldPosition(new THREE.Vector3()).project(camera);
      const projectedMoon = moonGroup.getWorldPosition(new THREE.Vector3()).project(camera);
      const projectedSecurity = ringPlane
        .localToWorld(new THREE.Vector3(2.72, 0, 0))
        .project(camera);
      const anchors: Record<string, { x: number; y: number }> = {
        core: {
          x: (projectedCore.x * 0.5 + 0.5) * 100,
          y: (-projectedCore.y * 0.5 + 0.5) * 100,
        },
        security: {
          x: (projectedSecurity.x * 0.5 + 0.5) * 100,
          y: (-projectedSecurity.y * 0.5 + 0.5) * 100,
        },
        storage: {
          x: (projectedMoon.x * 0.5 + 0.5) * 100,
          y: (-projectedMoon.y * 0.5 + 0.5) * 100,
        },
      };
      satelliteGroups.forEach((group, index) => {
        const entity = orbitalEntities[index];
        if (!entity) return;
        const projected = group.getWorldPosition(new THREE.Vector3()).project(camera);
        anchors[entity.id] = {
          x: (projected.x * 0.5 + 0.5) * 100,
          y: (-projected.y * 0.5 + 0.5) * 100,
        };
      });
      onAnchorLayout(anchors);
    };

    const resize = () => {
      const rect = mount.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = Math.max(1, rect.width) / Math.max(1, rect.height);
      camera.updateProjectionMatrix();
      projectAnchorLayout();
    };
    const observer = new ResizeObserver(resize);
    observer.observe(mount);
    resize();

    let animationFrame = 0;
    let lastAnchorLayout = 0;
    const startTime = performance.now();
    const render = (now: number) => {
      const elapsed = reducedMotion ? 0 : (now - startTime) / 1000;
      const earthSpeed = state === "idle" ? 0 : state === "speaking" ? 0.16 : 0.085;
      globeGroup.rotation.y = -1.55 + elapsed * earthSpeed;
      if (orbitalScale) {
        moonGroup.rotation.y = 0.35 + elapsed * (state === "idle" ? 0 : 0.035);
        moonGroup.rotation.x = -0.12 + Math.sin(elapsed * 0.08) * 0.04;
        satelliteGroups.forEach((group, index) => {
          const base = group.userData.presentationQuaternion as THREE.Quaternion | undefined;
          if (!base) return;
          const adjustment = calibrationRef.current.satelliteRotations[index] ?? [0, 0, 0];
          const adjustmentQuaternion = new THREE.Quaternion().setFromEuler(new THREE.Euler(
            THREE.MathUtils.degToRad(adjustment[0]),
            THREE.MathUtils.degToRad(adjustment[1]),
            THREE.MathUtils.degToRad(adjustment[2]),
            "XYZ",
          ));
          group.quaternion.copy(base).multiply(adjustmentQuaternion);
          const modelType = group.userData.modelType as number;
          const spinAngle = elapsed * orbitalSpinSpeeds[index];
          if (modelType === 0 || modelType === 1) {
            // Two- and three-wing satellites spin around their authored
            // antenna axis, preserving the camera-facing textured wing side.
            const antennaAxis = (group.userData.antennaAxis as THREE.Vector3).clone().normalize();
            group.quaternion.multiply(
              new THREE.Quaternion().setFromAxisAngle(antennaAxis, spinAngle),
            );
          } else {
            // ISS replacements retain the previously approved Earth-radial
            // spindle axis through their fixed position.
            const earthwardAxis = group.position.clone().negate().normalize();
            group.quaternion.premultiply(
              new THREE.Quaternion().setFromAxisAngle(earthwardAxis, spinAngle),
            );
          }
        });
        eventShuttles.forEach(({ group, modelRoot, direction }, index) => {
          group.visible = true;
          const progress = direction === "inbound" ? 0.68 : 0.42;
          const nextProgress = Math.min(progress + 0.012, 1);
          const currentPosition = new THREE.Vector3();
          const nextPosition = new THREE.Vector3();
          if (direction === "inbound") {
            currentPosition.set(
              THREE.MathUtils.lerp(-4.7, -0.9, progress),
              THREE.MathUtils.lerp(2.55, 0.35, progress) + Math.sin(progress * Math.PI) * 0.5,
              0.45,
            );
            nextPosition.set(
              THREE.MathUtils.lerp(-4.7, -0.9, nextProgress),
              THREE.MathUtils.lerp(2.55, 0.35, nextProgress) + Math.sin(nextProgress * Math.PI) * 0.5,
              0.45,
            );
          } else {
            currentPosition.set(
              THREE.MathUtils.lerp(0.75, 4.7, progress),
              THREE.MathUtils.lerp(-0.35, -2.35, progress) + Math.sin(progress * Math.PI) * 0.42,
              0.5,
            );
            nextPosition.set(
              THREE.MathUtils.lerp(0.75, 4.7, nextProgress),
              THREE.MathUtils.lerp(-0.35, -2.35, nextProgress) + Math.sin(nextProgress * Math.PI) * 0.42,
              0.5,
            );
          }
          const manualPosition = calibrationRef.current.shuttlePositions[index];
          group.position.set(manualPosition[0], manualPosition[1], manualPosition[2]);
          const movement = nextPosition.sub(currentPosition).normalize();
          // Discovery is authored nose-first on -X; the launch stack uses +Y.
          const authoredNose = direction === "inbound"
            ? new THREE.Vector3(-1, 0, 0)
            : new THREE.Vector3(0, 1, 0);
          group.quaternion.setFromUnitVectors(authoredNose, movement);
          group.rotateOnAxis(authoredNose, index * 0.35);
          const manualRotation = calibrationRef.current.shuttleRotations[index];
          // The carrier handles the route direction; these rotations are
          // applied directly to the shuttle model's own authored axes.
          modelRoot.rotation.set(
            THREE.MathUtils.degToRad(manualRotation[0]),
            THREE.MathUtils.degToRad(manualRotation[1]),
            THREE.MathUtils.degToRad(manualRotation[2]),
            "XYZ",
          );
          // Fixed from the actual GLB coordinate systems: Discovery's
          // fuselage is authored on Z; Atlantis' transformed root lies on X.
          const longitudinalAxis = direction === "inbound"
            ? new THREE.Vector3(0, 0, 1)
            : new THREE.Vector3(1, 0, 0);
          modelRoot.rotateOnAxis(
            longitudinalAxis,
            elapsed * shuttleLongitudinalSpinSpeeds[index],
          );
        });
      }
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
      if (orbitalScale && now - lastAnchorLayout >= 66) {
        projectAnchorLayout();
        lastAnchorLayout = now;
      }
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
      moonSurfaceMap.dispose();
      scene.traverse((object) => {
        const disposable = object as THREE.Object3D & {
          geometry?: THREE.BufferGeometry;
          material?: THREE.Material | THREE.Material[];
        };
        disposable.geometry?.dispose();
        if (Array.isArray(disposable.material)) {
          disposable.material.forEach((material) => material.dispose());
        } else {
          disposable.material?.dispose();
        }
      });
      renderer.domElement.remove();
    };
  }, [calibrationLoaded, onAnchorLayout, orbitalScale, securityLocked, state, widgetScale]);
  return (
    <div className={`cinematic-earth cinematic-earth-${state}`} aria-hidden={!orbitalScale} ref={mountRef}>
      <small className="earth-source">ALL-is-One 360° WebGL · Előnézet</small>
      {orbitalScale && (
        <>
          <button
            className="orbital-calibration-toggle calibration-side-right"
            aria-label="Kalibrációs panel megnyitása"
            onClick={() => setCalibrationOpen(true)}
            type="button"
          >
            ‹
          </button>
          {calibrationOpen && (
            <div className="orbital-calibration-panel calibration-side-right">
              <header>
                <strong>Objektum beállítása</strong>
                <span className="calibration-header-actions">
                  <button aria-label="Panel elrejtése" onClick={() => setCalibrationOpen(false)} type="button">×</button>
                </span>
              </header>
              <select value={calibrationTarget} onChange={(event) => setCalibrationTarget(Number(event.target.value))}>
                {orbitalEntities.map((entity, index) => <option key={entity.id} value={index}>{entity.label} · műhold</option>)}
                <option value={7}>Bejövő sikló</option>
                <option value={8}>Kimenő sikló · Atlantis</option>
              </select>
              {calibrationTarget >= 7 && (
                <p className="calibration-origin-note">Föld középpontja: X 0 · Y 0 · Z 0</p>
              )}
              {(calibrationTarget < 7
                ? ["Forgatás X", "Forgatás Y", "Dőlés Z"]
                : ["Pozíció X", "Pozíció Y", "Mélység Z", "Forgatás X", "Forgatás Y", "Forgatás Z"]
              ).map((label, axis) => {
                const value = calibrationTarget < 7
                  ? calibration.satelliteRotations[calibrationTarget][axis]
                  : axis < 3
                    ? calibration.shuttlePositions[calibrationTarget - 7][axis]
                    : calibration.shuttleRotations[calibrationTarget - 7][axis - 3];
                const positionControl = calibrationTarget >= 7 && axis < 3;
                return (
                  <label key={label}>
                    <span>{label}<output>{value.toFixed(positionControl ? 2 : 0)}{positionControl ? "" : "°"}</output></span>
                    <input
                      type="range"
                      min={positionControl ? -5 : -180}
                      max={positionControl ? 5 : 180}
                      step={positionControl ? 0.01 : 1}
                      value={value}
                      disabled={calibrationLocked}
                      onChange={(event) => updateCalibrationValue(axis, Number(event.target.value))}
                    />
                  </label>
                );
              })}
              <button
                className={`calibration-lock ${calibrationLocked ? "locked" : ""}`}
                onClick={toggleCalibrationLock}
                type="button"
              >
                {calibrationLocked ? "🔒 Pozíciók rögzítve" : "🔓 Szerkesztés engedélyezve"}
              </button>
            </div>
          )}
        </>
      )}
    </div>
  );
}
