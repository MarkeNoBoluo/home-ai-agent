# Home AI Agent (智能居家 AI 助手)

## What This Is

A personal learning project for building a home smart management system powered by AI. The system runs on a Raspberry Pi 4B 8GB hub (24/7 operation) and provides voice-first interaction, web retrieval capabilities, IoT device control, and visual image recognition. Designed for single-user personal use to explore AI agent development, IoT integration, and privacy-preserving smart home technologies.

## Core Value

**Voice-first AI assistant with offline capabilities and long-term memory** — Users can naturally interact with the system through voice commands without constant internet dependency, while maintaining persistent knowledge of preferences, habits, and context across sessions.

## Requirements

### Validated

- [x] INFRA-01: SSH access, auto-restart on failure, hardened security (Phase 1: Foundation & Infrastructure)
- [x] INFRA-02: Modular architecture with hot-pluggable components (Phase 1: Foundation & Infrastructure)
- [x] INFRA-03: Local database operational and accessible (Phase 1: Foundation & Infrastructure)
- [x] INFRA-04: Logging and monitoring system (Phase 1: Foundation & Infrastructure)

### Active

- [ ] Offline wake word detection ("Hey Assistant" or similar)
- [ ] Local speech recognition with acceptable accuracy
- [ ] Offline text-to-speech synthesis
- [ ] Natural daily conversation and emotional companionship
- [ ] Long-term memory of user preferences and context
- [ ] Customizable AI persona configuration
- [ ] Web retrieval with RAG (Retrieval-Augmented Generation)
- [ ] Tool calling for information gathering
- [ ] News queries and summarization
- [ ] IoT device control (MQTT, HomeKit, Mi Home, Zigbee)
- [ ] Automation scene linkage
- [ ] Device status query and monitoring
- [ ] Visual security detection (presence/absence anomalies)
- [ ] Event trigger mechanism for visual events

### Out of Scope

- **Multi-user support** — Designed for personal single-user use only, multi-user architecture adds unnecessary complexity
- **Mobile-first interface** — Voice-first interaction, mobile app deferred to v2+
- **Cloud-only processing** — Offline capability is core value; cloud dependency minimized
- **Real-time video streaming** — Basic security detection focus, continuous video stream processing not in scope
- **Advanced media controls** — Music/video casting integration deferred, focusing on core AI/IoT interaction first
- **Third-party app ecosystem** — Closed system for personal use, no public API or plugin system planned

## Context

### Technical Environment
- **Primary Hub**: Raspberry Pi 4B 8GB running 24/7 as central hub
- **Compute Supplement**: Gaming laptop with NVIDIA 1080 for high-compute tasks
- **IoT Ecosystem**: ESP32/ESP8266, ST-FT86, Arduino boards as peripheral nodes
- **LLM Strategy**: Cloud API calls (OpenAI/Claude/DeepSeek) for core intelligence, local processing for voice/perception
- **Primary Language**: Python (AI/IoT ecosystem align)
- **Interface**: Offline voice wake word + Web dashboard
- **Privacy Model**: Encrypted cloud data acceptable for cloud capabilities; local-first processing preferred

### Prior Experience
This is a personal learning project to explore:
- AI agent architecture and tool calling patterns
- IoT protocol integration (MQTT, Zigbee, HomeKit)
- Offline speech processing and synthesis
- Computer vision for security applications
- Long-term memory and persona systems

### Known Technical Challenges
1. **Speech Recognition Accuracy** — Offline models may have lower accuracy than cloud services; need testing and tuning
2. **Wake Word False Positives** — Local wake word detection can trigger unexpectedly; requires sensitivity adjustment
3. **Network Interruption Resilience** — Cloud LLM API calls fail when offline; need graceful degradation strategies
4. **Cross-Platform IoT Protocols** — MQTT, HomeKit, Mi Home, Zigbee have different integration patterns; need unified abstraction
5. **Resource Constraints** — Raspberry Pi has limited compute; need optimization for real-time voice processing

## Constraints

- **Tech Stack**: Python-centric development (AI/IoT ecosystem); evaluation of specific libraries for wake word, speech, and vision
- **Hardware**: Raspberry Pi 4B 8GB as permanent hub; laptop as supplementary compute
- **Connectivity**: Graceful degradation required for network interruptions
- **Skill Level**: Developer has basic Python reading skills, not expert level; prefer well-documented libraries
- **Timeline**: No hard deadline; personal project allowing incremental development and iteration
- **Testing**: Comprehensive unit tests and integration automated tests required for each module
- **Privacy**: Local-first processing preferred; cloud APIs acceptable with encryption for cloud-capable features

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Raspberry Pi as permanent hub | Low power 24/7 operation, sufficient for core AI tasks, local privacy control | ✓ Validated (Phase 1) |
| Python as primary language | Best AI/IoT ecosystem coverage, accessible documentation, rapid prototyping | ✓ Validated (Phase 1) |
| Cloud LLM APIs for core intelligence | State-of-the-art performance not achievable with local models; acceptable privacy tradeoff with encryption | Pending |
| Offline voice wake word | Essential for voice-first interaction; reduces cloud dependency | Pending |
| Modular architecture | Enables incremental development from simple to complex; isolates failures | ✓ Validated (Phase 1) |

---
*Last updated: 2026-04-01 after Phase 1 completion*