import { useEffect, useRef } from 'react';
import * as THREE from 'three';

export function NetworkScene3D({
  density = 40,
  opacity = 1,
  interactive = true,
  colorScheme = 'full',
  fixedPosition = false,
}) {
  const mountRef = useRef(null);

  useEffect(() => {
    const mount = mountRef.current;
    if (!mount) return;

    let width = mount.clientWidth || window.innerWidth;
    let height = mount.clientHeight || window.innerHeight;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(60, width / height, 0.1, 1000);
    camera.position.z = 28;

    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setSize(width, height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    mount.appendChild(renderer.domElement);

    const subtle = colorScheme === 'subtle';
    const palette = subtle
      ? [0x35424f, 0x35424f, 0x35424f, 0x35424f]
      : [0xff4d4d, 0x4da3ff, 0x4dff88, 0xffd24d];

    const group = new THREE.Group();
    scene.add(group);

    const nodeGeo = new THREE.SphereGeometry(0.28, 12, 12);
    const nodes = [];
    for (let i = 0; i < density; i++) {
      const color = palette[Math.floor(Math.random() * palette.length)];
      const mat = new THREE.MeshBasicMaterial({
        color,
        transparent: true,
        opacity: subtle ? 0.35 : 0.9,
      });
      const mesh = new THREE.Mesh(nodeGeo, mat);
      const radius = 15;
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.acos(Math.random() * 2 - 1);
      const spread = 0.4 + Math.random() * 0.6;
      mesh.position.set(
        radius * Math.sin(phi) * Math.cos(theta) * spread,
        radius * Math.sin(phi) * Math.sin(theta) * spread,
        radius * Math.cos(phi) * spread
      );
      mesh.userData = { pulseOffset: Math.random() * Math.PI * 2 };
      group.add(mesh);
      nodes.push(mesh);
    }

    const edgeMat = new THREE.LineBasicMaterial({
      color: subtle ? 0x1e2833 : 0x3a5a7a,
      transparent: true,
      opacity: subtle ? 0.25 : 0.5,
    });
    const edgePoints = [];
    for (let i = 0; i < nodes.length; i++) {
      for (let j = i + 1; j < nodes.length; j++) {
        if (nodes[i].position.distanceTo(nodes[j].position) < 8 && Math.random() > 0.78) {
          edgePoints.push(nodes[i].position.clone(), nodes[j].position.clone());
        }
      }
    }
    const edgeGeo = new THREE.BufferGeometry().setFromPoints(edgePoints);
    const edges = new THREE.LineSegments(edgeGeo, edgeMat);
    group.add(edges);

    const particleCount = subtle ? 100 : 220;
    const particleGeo = new THREE.BufferGeometry();
    const positions = new Float32Array(particleCount * 3);
    for (let i = 0; i < particleCount; i++) {
      positions[i * 3] = (Math.random() - 0.5) * 60;
      positions[i * 3 + 1] = (Math.random() - 0.5) * 60;
      positions[i * 3 + 2] = (Math.random() - 0.5) * 60;
    }
    particleGeo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    const particleMat = new THREE.PointsMaterial({
      color: 0x5a7a9a,
      size: 0.06,
      transparent: true,
      opacity: subtle ? 0.25 : 0.5,
    });
    const particles = new THREE.Points(particleGeo, particleMat);
    scene.add(particles);

    let mouseX = 0;
    let mouseY = 0;
    const handleMouse = (e) => {
      mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
      mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
    };
    if (interactive) window.addEventListener('mousemove', handleMouse);

    const clock = new THREE.Clock();
    let raf;
    const animate = () => {
      const t = clock.getElapsedTime();
      group.rotation.y = t * 0.06 + (interactive ? mouseX * 0.3 : 0);
      group.rotation.x = Math.sin(t * 0.05) * 0.15 + (interactive ? mouseY * 0.15 : 0);
      particles.rotation.y = t * 0.015;

      for (const n of nodes) {
        const s = 1 + Math.sin(t * 1.5 + n.userData.pulseOffset) * 0.15;
        n.scale.setScalar(s);
      }

      renderer.render(scene, camera);
      raf = requestAnimationFrame(animate);
    };
    animate();

    const handleResize = () => {
      width = mount.clientWidth || window.innerWidth;
      height = mount.clientHeight || window.innerHeight;
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
      renderer.setSize(width, height);
    };
    window.addEventListener('resize', handleResize);

    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener('resize', handleResize);
      if (interactive) window.removeEventListener('mousemove', handleMouse);
      nodeGeo.dispose();
      edgeGeo.dispose();
      particleGeo.dispose();
      particleMat.dispose();
      edgeMat.dispose();
      nodes.forEach((n) => n.material.dispose());
      renderer.dispose();
      if (mount.contains(renderer.domElement)) mount.removeChild(renderer.domElement);
    };
  }, [density, opacity, interactive, colorScheme]);

  return (
    <div
      ref={mountRef}
      style={{
        position: fixedPosition ? 'fixed' : 'absolute',
        inset: 0,
        opacity,
        pointerEvents: 'none',
        zIndex: 0,
        overflow: 'hidden',
      }}
    />
  );
}
