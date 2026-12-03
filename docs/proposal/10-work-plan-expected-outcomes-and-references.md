# Work Plan, Expected Outcomes, and References

## Revised Submission Scope

The submission deadline is **November 29, 2026 at 11:00 ICT (Bangkok)**. The original six-week plan ran from October 3 to November 14, 2026 and budgeted 27 hours of work plus 3 hours of reserve. That plan provides the original effort estimate. The current handoff follows the smaller milestones below. The **USD 20 API cap** remains in effect.

| Priority | Work | Evidence for the handoff |
| :--- | :--- | :--- |
| 1 | Prepare the official KB and freeze 30 cases, references, and three batches | Preflight confirms that every expected passage is an approved KB row and that each exact span exists in it |
| 2 | Run Static RAG with structured diagnosis and deterministic scoring | Case-level retrieved IDs, predictions, and scores |
| 3 | Add the retrieval-only feedback loop, calibrate the match threshold on development data, and run both conditions | Calibration artifact, Batch 1 route and validation log, and paired Batch 2 outcomes |
| 4 | Prepare the presentation and offline back-office demo | A trace from researcher-provided evidence to memory use and the Batch 2 comparison |

## Contingency Plan

| Risk | Response |
| :--- | :--- |
| A reference is absent from the KB | Fix the benchmark before freezing and running it. Record an unexpected missing reference as a KB gap |
| Batch 1 finds no qualifying retrieval misses | Report the trigger count and the empty memory store |
| Generated anchors fail validation | Quarantine them and preserve the rejection reasons |
| Batch 2 results are flat or negative | Preserve and report the observed results |
| The measured run is incomplete at handoff | Label any illustrative demo as such and report which results are available |

## Expected Outputs

1. An attributed official KB and 30 frozen synthetic cases with technician-verified reference evidence.
2. Static and self-improving diagnostic RAG runs with one automatic Batch 1 memory update.
3. A case-level comparison of Evidence Hit@2, Hit@5, and expected rank, with a control-case harm check and candidate, validation, and quarantine logs.
4. A presentation and an offline back-office demonstration of the human preparation, automatic update, and later retrieval.

## Expected Outcome

The study tests whether evidence-linked query anchors improve retrieval on unseen support cases and whether any retrieval change is accompanied by a change in diagnosis. Results are limited to the frozen benchmark and run configuration.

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
