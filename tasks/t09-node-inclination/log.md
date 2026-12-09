# Log: Edge-on angle at merger from the nodes of the strain on the sphere

Append only, one line per entry, newest last.

2026-12-02 — task created.
- 2026-12-02 S1: node finder and runner written, tested (4 nodes, |n.z|>0.997); 960 chunks run at IAS, 0 failures.
- 2026-12-02 S2: aggregate, plot, caption, result r-t09-node-edge-on.
- 2026-12-02 S3: scatter of theta_node, theta_plane vs theta_Q (prior, NRSur posterior): theta_plane = theta_Q (median diff 0.5 deg); theta_node >= theta_Q by geometry (angle to a line vs to a plane); prior CDFs match sin and 1-cos. No bug.
- 2026-12-02 ruling: theta_node dropped as a definition of edge-on (angle to a line, not the plane; S3). Headline now theta_Q and theta_plane: NRSur posterior P(theta_plane<20 deg)=0.82 vs prior 0.33. Plot remade (S2/theta_Q_plane_models), old one archived.
