# Work Plan, Expected Outcomes, and References

## Work Plan: October 3–November 14, 2026

The project is limited to approximately five hours per week for six weeks. Planned work uses 27 hours, with 3 hours reserved for delays and rework.

The implementation runs on the researcher's personal computer with an existing OpenAI API key. API expenditure is capped at **USD 20**:

| Cost Area | Cap |
| :--- | ---: |
| Synthetic dialogue generation | USD 4 |
| Development and debugging | USD 4 |
| Three-batch diagnosis and memory generation | USD 5 |
| RAGAS evaluation | USD 4 |
| Reserve | USD 3 |

Usage is logged after each phase. If the cap is at risk, pilot calls are reduced before the frozen sequential comparison is changed.

| Week | Date Range | Work Package | Work | Reserve | Deliverable |
| :--- | :--- | :--- | ---: | ---: | :--- |
| 1 | Oct 3–10 | Build the attributed Tuya camera KB; freeze labels, batch protocol, routes, schemas, thresholds, and metrics | 4.5 h | 0.5 h | Frozen experimental protocol and KB |
| 2 | Oct 10–17 | Generate and manually validate 24 conversations; assign three batches and predefined cross-batch pattern links | 4.5 h | 0.5 h | Frozen dataset **(Milestone 1)** |
| 3 | Oct 17–24 | Implement static RAG, structured diagnosis, deterministic scoring, and selected RAGAS metrics | 4.5 h | 0.5 h | Static end-to-end run on pilot cases |
| 4 | Oct 24–31 | Implement feedback router, grounded Q&A generation, corrective writer, validator, quarantine, and memory retrieval | 4.5 h | 0.5 h | Working autonomous loop **(Milestone 2)** |
| 5 | Oct 31–Nov 7 | Freeze code and run both conditions through the three sequential batches once | 4.5 h | 0.5 h | Results, memory audit log, and learning curve **(Milestone 3)** |
| 6 | Nov 7–14 | Analyze helped/harmed cases, document limitations, and prepare report and offline demo | 4.5 h | 0.5 h | Final report and demonstration **(Milestone 4)** |

## Six-Week Gantt View

| Activity | W1 | W2 | W3 | W4 | W5 | W6 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Protocol and KB | ● |  |  |  |  |  |
| Dataset and batch design | ● | ● |  |  |  |  |
| Static RAG and RAGAS |  |  | ● |  |  |  |
| Autonomous memory loop |  |  |  | ● |  |  |
| Frozen sequential experiment |  |  |  |  | ● |  |
| Analysis, report, and demo |  |  |  |  | ● | ● |
| Reserved recovery time | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ |

## Priority Order and Stop Rules

1. Valid frozen KB, cases, and temporal links.
2. Working static RAG and deterministic diagnosis scoring.
3. Automatic corrective-memory route and validation.
4. Grounded Q&A/query-anchor route.
5. RAGAS Faithfulness and Response Relevancy.
6. Qualitative analysis and presentation polish.

If implementation overruns, reduce generated query variations from three to two and run only RAGAS Faithfulness before removing any temporal control or validator. Do not add another model, retrieval framework, UI, prompt optimizer, or live feedback source.

## Contingency Plan

| Risk | Response |
| :--- | :--- |
| Synthetic cases are repetitive or unsupported | Reject and regenerate them before the experiment; never modify batches after Batch 1 begins |
| Batch 1 produces too few useful signals | Use the predefined challenging scenarios and report the observed route counts without post-hoc case replacement |
| Validator rejects most generated memory | Report the low acceptance result; do not relax thresholds after seeing later-batch performance |
| RAGAS cost or runtime is higher than expected | Retain Faithfulness for all cases and limit Response Relevancy before changing core task metrics |
| Structured generation fails | Retry once with the identical input; quarantine persistent failures |
| Vector-store setup consumes excess time | Use local ChromaDB similarity search without reranking |
| Autonomous memory harms performance | Preserve and analyze the negative result rather than tuning after the later batches |

## Expected Outputs

1. A small attributed Tuya smart-camera KB and a frozen 24-case, three-batch synthetic dataset.
2. Static and self-improving diagnostic RAG conditions.
3. An autonomous feedback router with grounded Q&A generation and corrective-memory generation.
4. An automatic validator, quarantine log, and auditable collective experience-memory collection.
5. A reproducible evaluation containing Diagnosis Accuracy, Repeated Error Rate, Evidence Hit Rate, memory metrics, and selected RAGAS scores.
6. A learning-curve chart and helped/harmed case analysis.
7. A proposal/report and offline demonstration; implementation code is retained locally but is not a separate required submission artifact.

## Expected Outcome

The project will demonstrate a complete offline self-improvement cycle and determine whether automatically accumulated experience memory improves later unseen batches, remains neutral, or introduces harmful feedback. A flat or negative result remains valid because it reveals limitations of autonomous memory construction.

## Expected Impact

The project will provide preliminary evidence about whether feedback-driven collective memory merits further investigation for smart-camera support RAG. It does not claim production readiness, autonomous customer resolution, cost savings, or statistical generalizability.

## References (APA 7th Edition)

1. Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024). Self-RAG: Learning to retrieve, generate, and critique through self-reflection. *International Conference on Learning Representations*. https://openreview.net/forum?id=hSyW5go0v8
2. Chroma. (n.d.). *Chroma documentation*. https://docs.trychroma.com/
3. Es, S., James, J., Espinosa-Anke, L., & Schockaert, S. (2024). RAGAs: Automated evaluation of retrieval augmented generation. *Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations*, 150–158. https://doi.org/10.18653/v1/2024.eacl-demo.16
4. Grand View Research. (2026). *Thailand smart home market size & outlook, 2026–2033*. https://www.grandviewresearch.com/horizon/outlook/smart-home-market/thailand
5. Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the Association for Computational Linguistics, 12*, 1417–1440. https://doi.org/10.1162/tacl_a_00713
6. Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems, 33*, 9459–9474. https://arxiv.org/abs/2005.11401
7. Nogueira, R., Yang, W., Lin, J., & Cho, K. (2019). Document expansion by query prediction. *arXiv*. https://arxiv.org/abs/1904.08375
8. OpenAI. (n.d.). *API documentation*. https://platform.openai.com/docs/
9. Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). Reflexion: Language agents with verbal reinforcement learning. *Advances in Neural Information Processing Systems, 36*. https://doi.org/10.52202/075280-0377
10. Tuya. (2023, April 17). *The device has never recorded any cloud storage events?* Tuya Support. https://support.tuya.com/en/security/_detail/Kcibzrzdf8un5
11. Tuya. (2024a, October 18). *The camera cannot use the motion detection function/playback function/recording function/upload video to cloud storage and SD card?* Tuya Support. https://support.tuya.com/en/help/_detail/K9hw4cw2tlqu8
12. Tuya. (2024b, August 6). *What should I do if there is no data in the video recording of the device?* Tuya Support. https://support.tuya.com/en/help/_detail/Kd0x8ulfpgqpa
13. Tuya. (2024c, August 6). *The camera cannot record or view real-time video and playback?* Tuya Support. https://support.tuya.com/en/help/_detail/K9hw4cytgledx
14. Tuya. (2025, August 12). *How can I enable notification pushing for the camera?* Tuya Support. https://support.tuya.com/en/help/_detail/K947j89st5zjv
15. Tuya. (2026a, May 12). *What should I do if the smart camera goes offline?* Tuya Support. https://support.tuya.com/en/help/_detail/K9hw4ev2789ai
16. Zhao, A., Huang, D., Xu, Q., Lin, M., Liu, Y.-J., & Huang, G. (2024). ExpeL: LLM agents are experiential learners. *Proceedings of the AAAI Conference on Artificial Intelligence, 38*(17), 19632–19642. https://doi.org/10.1609/aaai.v38i17.29936
17. Zhong, W., Guo, L., Gao, Q., Ye, H., & Wang, Y. (2023). MemoryBank: Enhancing large language models with long-term memory. *arXiv*. https://arxiv.org/abs/2305.10250
