# Visual QA and cheap-3D rejection

## Reject cheap AI-generated 3D

- centered floating object + gradient + bloom + particles without mechanism;
- endless orbit or pointer wobble instead of named camera states;
- every surface is glossy plastic;
- colored point lights without key/contact/background separation;
- razor edges, toy scale, implausible seams and inconsistent bevels;
- bloom is the only selection cue;
- all available post effects are enabled;
- mesh handlers mutate a different state from the DOM;
- desktop canvas is squeezed into mobile with the same DPR and precise targets;
- loading or context loss leaves a blank region;
- Canvas contains the only label, control or CTA;
- synthetic internals, geography or materials are presented as proof.

Correction order: meaning/state → silhouette/camera → materials → light/contact
→ interaction timing → adaptive routes → bounded atmosphere/post.

## Release checklist

- Direction: 3D has a named product role; camera and silhouette read at desktop
  and mobile; negative space protects DOM.
- Material: neutral PBR comparison passes; no clipped highlights, crushed black,
  banding, moire, seams, z-fighting or transparency sorting failures.
- Interaction: camera transitions interrupt/reverse; buttons have plausible
  travel and settle; pointer/touch/keyboard reach identical outcomes.
- Runtime: deterministic captures cover normal, mobile, reduced, fallback,
  selected/active and context-restored states.
- Performance: selected profile passes drawing pixels, calls, triangles,
  programs, memory estimate and frame distributions.
- Lifecycle: ten route cycles plateau; hidden/offscreen work stops; context loss
  restores fresh resources or stable fallback.
- Accessibility: automated checks are supplemented by keyboard, focus, screen
  reader and high-contrast review.
- Devices: physical iOS and Android supplement pinned headless screenshots.
