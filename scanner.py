# Mini SOC configuration (safe defaults)
scanner:
  default_ports: [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 3389, 3306, 5432, 8080]
  timeout_seconds: 1.0
  max_workers: 100
  delay_between_tasks_seconds: 0.01

detections:
  brute_force:
    fail_threshold: 5
    window_seconds: 300
  success_after_failures:
    min_failures_before_success: 3
