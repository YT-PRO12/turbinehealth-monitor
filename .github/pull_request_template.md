## Change summary
<!-- Describe the monitoring, threshold, alert, dashboard, or packaging change. -->

## Monitoring contract
- [ ] Sensor units and inclusive threshold boundaries are clear.
- [ ] Missing, non-finite, and implausible readings are handled explicitly.
- [ ] Aggregate health state remains consistent with the worst relevant sensor state.
- [ ] Alerts describe the threshold/data-quality condition without claiming confirmed equipment failure.
- [ ] Historical synthetic readings are not labeled as live telemetry or predictive maintenance.
- [ ] Demonstration thresholds are not presented as manufacturer specifications.

## Verification
```text
<!-- Include exact pytest, UI, and build commands and results. -->
```
- [ ] Threshold boundary and malformed-input tests cover the affected behavior.
- [ ] Alert ordering and data-age assumptions are reviewed.
- [ ] Verification evidence distinguishes local runs from CI.

## Reviewer notes
<!-- Include sensor/configuration changes and known operating limitations. -->