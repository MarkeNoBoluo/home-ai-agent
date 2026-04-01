# Home AI Agent (智能居家 AI 助手)

> A personal learning project for building a home smart management system powered by AI with offline voice capabilities.

## Project Overview

Home AI Agent is a voice-first smart home assistant designed for personal use and learning. It runs on a Raspberry Pi 4B 8GB hub (24/7 operation) and provides:

- 🎤 **Voice Conversation** — Offline wake word detection, local speech recognition, and TTS synthesis
- 🧠 **Long-term Memory** — Persistent user preferences and personalized AI persona
- 🌐 **Web Intelligence** — RAG-based information retrieval and tool calling
- 🏠 **IoT Hub** — Device control across MQTT, HomeKit, Mi Home, and Zigbee protocols
- 👁️ **Visual Recognition** — Security camera monitoring with presence/absence detection

## Core Features

### Voice-First Interaction
- Natural voice commands with offline wake word ("Hey Assistant")
- Local speech recognition with >85% accuracy for common phrases
- Offline text-to-speech synthesis
- Emotionally adaptive conversation responses

### Persistent Memory
- Automatically remembers user preferences across sessions
- Customizable AI persona (name, personality, speaking style)
- Context-aware memory retrieval

### Web Intelligence
- Web search and summarization via voice
- RAG (Retrieval-Augmented Generation) for enhanced responses
- News query capabilities

### Smart Home Integration
- Voice control for IoT devices
- Multi-protocol support (MQTT, HomeKit, Mi Home, Zigbee)
- Automation scene triggers
- Real-time device status monitoring

### Security & Vision
- Anomaly detection for security cameras
- Event logging with timestamped images
- Proactive voice notifications

## Technology Stack

**Hardware:**
- Raspberry Pi 4B 8GB (core hub)
- ESP32/ESP8266, ST-FT86, Arduino boards (IoT nodes)
- Gaming laptop with NVIDIA 1080 (compute supplement)

**Software:**
- Python 3.11+ (primary language)
- SQLite + SQLAlchemy (data storage)
- LangChain (LLM framework)
- Porcupine (wake word)
- Whisper.cpp/Vosk (speech-to-text)
- Piper TTS (text-to-speech)
- OpenCV (vision)
- Various IoT protocol libraries (paho-mqtt, HAP-python, etc.)

**Model:**
- Cloud LLM APIs (OpenAI/Claude/DeepSeek) for core intelligence
- Local models for voice processing and vision

## Project Structure

```
home-ai-agent/
├── .planning/          # Project management documents
│   ├── PROJECT.md      # Project context and decisions
│   ├── REQUIREMENTS.md # Structured requirements
│   ├── ROADMAP.md      # Phased development roadmap
│   ├── STATE.md        # Current project state
│   └── config.json     # Project configuration
│
├── src/                # Source code (see ROADMAP.md for structure)
├── tests/              # Unit, integration, and E2E tests
├── config/             # Configuration files
├── data/               # Persistent data storage
├── logs/               # Application logs
├── models/             # ML models (downloaded)
├── scripts/            # Utility scripts
└── docs/               # Documentation
```

## Development Roadmap

The project follows a 6-phase roadmap for incremental delivery:

| Phase | Name | Goal | Status |
|-------|------|------|--------|
| 1 | Foundation & Infrastructure | Raspberry Pi hub setup with modular framework | Ready to start |
| 2 | Voice Conversation System | Offline voice interaction | Planned |
| 3 | Long-Term Memory & Personalization | Persistent user context | Planned |
| 4 | Web Retrieval & Intelligence | RAG-based information gathering | Planned |
| 5 | IoT Hub & Device Control | Smart device integration | Planned |
| 6 | Visual Recognition | Security monitoring | Planned |

See `.planning/ROADMAP.md` for detailed phase breakdown, success criteria, and dependency analysis.

## Getting Started

### Prerequisites

- Raspberry Pi 4B 8GB
- MicroSD card (32GB+ recommended)
- Python 3.11 or higher
- IoT devices (for Phase 5)
- Camera module (for Phase 6)

### Quick Start

1. **Set up Raspberry Pi**
   ```bash
   # Flash Raspberry Pi OS Lite (64-bit) to microSD
   # Enable SSH and configure Wi-Fi
   # Boot Pi and note the IP address
   ```

2. **Access planning documents**
   ```bash
   # View project roadmap
   cat .planning/ROADMAP.md
   
   # View current project state
   cat .planning/STATE.md
   
   # View detailed requirements
   cat .planning/REQUIREMENTS.md
   ```

3. **Begin Phase 1 development**
   - Follow the directory structure proposal in ROADMAP.md
   - Set up Core framework (see Phase 1 plans)
   - Implement database and logging system

### Development Workflow

This project follows the **GSD (Get Shit Done) methodology** for structured development:

1. **Roadmap Created** ✅ (current stage)
2. **Plan Phase** — Create detailed implementation plan for current phase
3. **Execute Phase** — Implement plan with tests
4. **Verify Phase** — Validate success criteria
5. **Transition** — Move to next phase

Use the command `/gsd-plan-phase 1` to start planning Phase 1: Foundation & Infrastructure.

## Testing

Comprehensive testing is required for each phase:

- **Unit tests**: pytest for individual modules
- **Integration tests**: Module interaction tests
- **End-to-end tests**: User journey tests
- **Performance tests**: Resource usage on Raspberry Pi
- **Manual tests**: Voice and IoT interactions with real hardware

Run tests:
```bash
pytest tests/unit/
pytest tests/integration/
pytest tests/e2e/
```

## Documentation

- **Setup Guide**: Hardware setup and OS configuration (coming in Phase 1)
- **Configuration Guide**: System configuration details (coming in Phase 1)
- **API Reference**: Module documentation (coming in each phase)
- **Troubleshooting**: Common issues and solutions (coming in Phase 1)

## Constraints & Considerations

- **Skill Level**: Python basics assumed; rapid learning approach
- **Timeline**: No hard deadline; personal project allowing incremental development
- **Privacy**: Local-first processing; cloud APIs with encryption acceptable
- **Hardware**: Raspberry Pi 4B 8GB as permanent hub; laptop for compute-intensive tasks
- **Testing**: Comprehensive tests required for each module

## Key Risks

| Risk | Mitigation |
|------|------------|
| Speech recognition accuracy | Test multiple offline STT models; tune sensitivity |
| Wake word false positives | Test multiple engines; implement cooldown periods |
| Cloud API failures | Graceful degradation with cached responses |
| IoT protocol incompatibility | Start with MQTT; implement protocol adapters |
| Raspberry Pi resource constraints | Profile usage; offload compute to laptop |

See `.planning/ROADMAP.md` for complete risk mitigation strategies.

## Contributing

This is a personal learning project. While contributions are welcome, please note:

1. Open an issue to discuss proposed changes
2. Follow the GSD methodology for phased development
3. Ensure comprehensive tests for new features
4. Update documentation in `docs/` and `.planning/` as needed

## License

[License to be determined]

## Acknowledgments

Built with:
- Raspberry Pi Foundation
- OpenAI, Anthropic, DeepSeek (LLM APIs)
- LangChain framework
- Python community libraries

---

**Project Status**: 🟡 Planning Stage — Roadmap created, ready to begin Phase 1

**Last Updated**: 2026-04-01

**Next Step**: Run `/gsd-plan-phase 1` to create detailed implementation plan for Foundation & Infrastructure