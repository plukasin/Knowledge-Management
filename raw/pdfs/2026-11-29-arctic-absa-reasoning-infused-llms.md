---
title: "2601.03940"
source_origin: "https://arxiv.org/pdf/2601.03940"
source_url: "https://arxiv.org/abs/2601.03940"
captured_date: 2026-11-29
extractor: docling
---

## Large-Scale Aspect-Based Sentiment Analysis with Reasoning-Infused LLMs

Paweł Liskowski Snowflake Inc.

Pozna´n, Poland

## Abstract

We introduce Arctic-ABSA, a collection of powerful models for real-life aspect-based sentiment analysis (ABSA). Our models are tailored to commercial needs, trained on a large corpus of public data alongside carefully generated synthetic data, resulting in a dataset 20 times larger than SemEval14. We extend typical ABSA models by expanding the number of sentiment classes from the standard three (positive, negative, neutral) to five, adding mixed and unknown classes, while also jointly predicting overall text sentiment and supporting multiple languages. We experiment with reasoning injection by fine-tuning on Chain-ofThought (CoT) examples and introduce a novel reasoning pretraining technique for encoderonly models that significantly improves downstream fine-tuning and generalization. Our 395M-parameter encoder and 8B-parameter decoder achieve up to 10 percentage points higher accuracy than GPT-4o and Claude 3.5 Sonnet, while setting new state-of-the-art results on the SemEval14 benchmark. A single multilingual model maintains 87-91% accuracy across six languages without degrading English performance. We release ABSA-mix, a large-scale benchmark aggregating 17 public ABSA datasets across 92 domains.

## 1 Introduction

In recent years, aspect-based sentiment analysis (ABSA) has emerged as an essential technique in natural language processing. Unlike traditional sentiment analysis, which classifies the overall polarity of a text, ABSA identifies sentiments associated with specific aspects mentioned within the input. Formally, given a text t and a set of target aspects A = {a1, . . . , an}, the goal is to predict a sentiment polarity spi ∈ {positive, negative, neutral} for each aspect ai.

While this formulation is standard in research, real-world applications demand more nuanced Krzysztof Jankowski Snowflake Inc.

Warsaw, Poland

ABSA systems. First, customer feedback often contains mixed or ambiguous sentiments that do not fit neatly into standard polarity categories. Second, commercial use cases require multi-level analysis that combines sentence-level evaluation with aspect-level granularity-capturing both overall user sentiment and detailed feedback on specific features. Third, global deployment necessitates multilingual support, a challenge compounded by linguistic diversity and scarce annotated data in many languages. Meeting industry-level quality standards further requires scalable systems that generalize across diverse domains.

Large language models (LLMs) offer compelling advantages for addressing these challenges. Recent advances have yielded models with strong capabilities in contextual understanding and semantic representation-both critical for effective ABSA. By leveraging learned embedding spaces and reasoning abilities, LLMs can interpret complex sentiment expressions, including implicit opinions and figurative language that often confound traditional methods. Moreover, LLMs enable the development of synthetic data pipelines, facilitating the generation of diverse, high-quality training samples and reducing reliance on costly manual annotation.

Motivated by these opportunities, we introduce Arctic-ABSA, a suite of models tailored for commercial-scale ABSA deployment. Our key contributions are:

- A suite of fine-tuned encoder-only and decoder-only LLMs, including thinking-mode variants trained on chain-of-thought (CoT) reasoning examples. Our 8B decoder sets new state-of-the-art on SemEval14 (91.8% on restaurants, 87.2% on laptops) while achieving 93% accuracy on ABSA-mix-10 percentage points above Claude 3.5 Sonnet. Even our 395M encoder outperforms 405B-parameter models on most benchmarks. A single mul-

tilingual encoder achieves 87-91% accuracy across six languages, demonstrating strong cross-lingual generalization.

- A novel upside-down synthetic data generation method that inverts the conventional ABSA workflow: rather than extracting sentiments from text, we generate text conditioned on predefined aspect-sentiment pairs, enabling scalable production of diverse, domainspanning training samples.
- An efficient pretraining technique that embeds reasoning capabilities into encoder-only LLMs, significantly improving training efficiency and downstream performance.
- ABSA-mix, a large-scale benchmark dataset combining 17 public ABSA sources across 92 domains, which we release to facilitate future research.

## 2 Related work

Model Architectures for ABSA. Aspect-based sentiment analysis has been extensively studied, with a variety of architectures proposed. Early approaches centered on encoder-only models based on BERT (Devlin et al., 2019a) and its variants, enhanced with task-specific architectural modifications such as local context focus (Li et al., 2021), domain adaptation (Rietzler et al., 2020), and relational graph attention (Wang et al., 2020). Encoder-decoder models also gained traction, with fine-tuned T5 (Raffel et al., 2023) and Tk-Instruct adopted in several studies (Ouyang et al., 2023; Scaria et al., 2023). With the rise of LLMs, researchers began exploring decoder-only models in both zero-shot and fine-tuned settings (Simmering and Huoviala, 2023; Šmíd et al., 2024).

Reasoning for Sentiment Analysis. Recent advances in reasoning-augmented LLMs have shown promise for complex NLP tasks. Chain-of-Thought (CoT) prompting (Wei et al., 2023) enables models to decompose problems into intermediate steps, improving performance on tasks requiring multistep inference. In ABSA, reasoning approaches have been applied through explicit rationale generation (Fei et al., 2023) and retrieval-augmented reasoning (Lai et al., 2024). The Self-Taught Reasoner (STaR) framework (Zelikman et al., 2022) demonstrated that models can bootstrap their own reasoning capabilities through iterative refinement. Our work extends these ideas by injecting reasoning directly into encoder pretraining, a direction that remains underexplored.

Synthetic Data for Sentiment Analysis. Data augmentation and synthetic data generation have become essential for improving model robustness, particularly in low-resource settings. Traditional approaches include back-translation, synonym replacement, and paraphrasing (Feng et al., 2021). More recently, LLMs have been used to generate training data at scale (Ye et al., 2022; Wang et al., 2023). For sentiment analysis specifically, prior work has explored generating labeled examples through prompting (Li et al., 2023). Our upside-down approach differs by inverting the typical workflow: instead of generating text and then labeling it, we specify aspect-sentiment pairs first and generate text that reflects those constraints, enabling precise control over data distribution.

Multilingual ABSA. Cross-lingual sentiment analysis presents unique challenges due to linguistic diversity and limited annotated resources in non-English languages. Early approaches relied on machine translation or cross-lingual embeddings (Barnes et al., 2018). Recent multilingual transformers such as mBERT and XLM-R (Conneau et al., 2020) have enabled zero-shot crosslingual transfer, though performance gaps remain between high- and low-resource languages. Our work demonstrates that a single encoder trained on translated data can achieve consistently strong performance across multiple languages without sacrificing English accuracy.

Our approach builds on these advances by combining reasoning-augmented training with both encoder-only and decoder-only architectures, while introducing novel techniques for synthetic data generation and reasoning injection in encoders.

## 3 Fine-tuning LLMs for ABSA

Our choice of architectures is motivated by recent trends in both decoder-only and encoder-only models. The availability of powerful decoder-only LLMs (Qwen et al., 2025; Dubey et al., 2024) and advances in reasoning techniques (Guo et al., 2025) make them attractive for ABSA. At the same time, the emergence of efficient, high-performing encoders (Warner et al., 2024; Breton et al., 2025; Boizard et al., 2025) and the historically strong performance of BERT-like models on ABSA tasks motivate the inclusion of an encoder-only variant.

Figure 1: Architecture of fine-tuned models (decoder and Encoder) alongside example input and output. The decoder-only model directly outputs a JSON response for all aspects, whereas the encoder-only model requires as many forward passes as there are aspects.

<!-- image -->

## 3.1 Decoder-only LLMs

We fine-tune LLaMA3.1-8B (Dubey et al., 2024) for ABSA using an instruction-tuning approach.

Our method formulates ABSA as a sequence-tosequence task. The input is a text passage combined with explicit instructions for aspect extraction and sentiment classification. The model is trained to generate structured outputs in JSON format, encoding both the extracted aspects and their associated sentiment polarities, along with an overall sentiment assessment of the passage.

We employ Low-Rank Adaptation (LoRA) (Hu et al., 2022) for parameter-efficient fine-tuning, which adds trainable low-rank matrices to the attention layers of the model. Our LoRA configuration uses a rank of 64 and an alpha of 128, applying adaptations to the query (Wq) and value (Wv) projection matrices in the self-attention layers of transformer blocks.

The training objective is causal language modeling, implemented via next-token prediction. We use a token-level cross-entropy loss, applying a loss mask that excludes input (prompt) tokens and computes the loss only on target (completion) tokens. Optimization is performed using the AdamW algorithm (Loshchilov and Hutter, 2019), with an effective batch size of 8, a learning rate of 5×10-5 , cosine annealing for learning rate scheduling, 1000 warm-up steps, and no weight decay.

## 3.2 Encoder-only LLMs

Decoder-only models, which typically consist of billions of parameters, are often computationally demanding to train and deploy, making them prohibitively expensive in scenarios where efficiency is a key consideration. To address this constraint, we explore ModernBERT (Warner et al., 2024), a lightweight, BERT-style encoder-only architecture that offers a strong balance between performance and computational cost.

We adapt ModernBERT-large (395M parameters) to the ABSA task by adding a task-specific classification head consisting of a linear layer that maps the final-layer [CLS] token representation to logits over five sentiment classes. Inputs to the model are structured as:

<!-- formula-not-decoded -->

The [SEP] token delineates the main text from the target aspect term and encourages the model to establish cross-attention between the term and relevant context within the text. For instances containing multiple aspects, we create separate input sequences for each aspect-text pair and process them independently.

Sentiment classification is based on the finallayer representation of the [CLS] token, passed through a fully connected layer to generate class logits. Formally:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We train the model using a cross-entropy loss function. Given the predicted probability distribution y and the one-hot ground truth label y∗ , the loss is computed as:

<!-- formula-not-decoded -->

where C is the number of sentiment classes.

Fine-tuning is performed using the AdamW optimizer with hyperparameters selected based on preliminary experimentation: a learning rate of 3×10-5 , batch size of 64, and training for 3 epochs. We apply a linear learning rate decay schedule (no warm-up) and a weight decay of 0.01 to regularize training and reduce overfitting. The optimizer updates both the pre-trained ModernBERT parameters and the added classification head. Figure 1 illustrates the fine-tuning process.

## 3.3 Reasoning injection

Inspired by the growing effectiveness of reasoningaugmented LLMs (Guo et al., 2025; OpenAI et al., 2024) and their application to ABSA (Lai et al., 2024; Fei et al., 2023), we develop variants of our models that explicitly incorporate reasoning into the training process.

To enable aspect-level reasoning, we augment the training dataset by generating reasoning chains for each sample. Our methodology follows a twophase process adapted from the Self-Taught Reasoner (STaR) framework (Zelikman et al., 2022):

- Initial Reasoning Generation. For each training sample containing a list of aspects, we prompt an LLM to produce a reasoning chain using few-shot examples (Brown et al., 2020) and CoT (Wei et al., 2023) prompting techniques.
- Reasoning Refinement. We verify the model's answer against the ground truth. If the output is incorrect, we prompt an LLM with both the original reasoning and the correct answer, instructing it to revise the reasoning to reach the correct conclusion.

To ensure our training data contains only highquality reasoning chains that effectively demonstrate the path to correct ABSA outcomes, we curate our datasets by discarding samples in which the refinement process either failed to produce the correct answer or the LLM refused to generate output.

We then implement a two-phase training process comprising pretraining and fine-tuning stages. During pretraining, we inject reasoning capabilities in a supervised manner by training the model to predict reasoning chains. In the fine-tuning phase, we mask out the reasoning chains and train the model solely on predicting the correct aspect-sentiment pairs. The specifics of the pretraining setup differ across model architectures, and we detail these differences in the following sections.

## 3.3.1 Decoder-only reasoning training

For decoder-only architectures, reasoning injection during pretraining can be implemented through either causal language modeling or supervised training. We adopt the latter by training the model to predict reasoning chains before making final predictions. Specifically, we extend our structured output format to include a leading key-value pair with the key &lt;thoughts&gt;, which precedes the aspectsentiment pairs.

This approach requires the model to first articulate its reasoning process-analyzing relationships between aspects and their contextual sentiment indicators-before generating the final structured output. By forcing the model to predict this reasoning chain as part of its target sequence, we teach it to develop systematic analytical thinking patterns. Our methodology aligns with chain-of-thought internalization research (Deng et al., 2023; Hao et al., 2024), where the goal is to develop models that incorporate the benefits of explicit reasoning while producing only the final answer at inference time.

## 3.3.2 Encoder-only thinking mode

To inject reasoning capabilities into encoder-only models, we utilize training data enriched with generated reasoning chains for each sample (cf. Section 3.3) and structure training examples using the following template:

```
<input text>: {} <input aspects>: {} <intermediate reasoning>: {} <output sentiments for aspects>: {}
```

During pretraining, we apply Masked Language Modeling (MLM) (Devlin et al., 2019b) to train the model to capture contextual dependencies within the input. Crucially, the structured template serves as a scaffold, guiding the model in understanding the relationships between the input text, aspects, reasoning chains, and final sentiment classifications. In the subsequent fine-tuning phase, we first attach a task-specific classification head and then train the model to predict aspect sentiments based on the learned representations in a supervised manner.

A key innovation in our approach is the targeted masking strategy, which operates as follows: first, a random 30% of tokens are selected for masking, ensuring that all sentiment classification tokens are included in this selection. Then, conventional MLM masking is applied, where 80% of the selected tokens are masked, 10% are replaced with random tokens, and the remaining 10% remain unchanged. Unlike random masking, the targeted strategy forces the model to always predict sentiment tokens during training. In this way, it creates a stronger learning signal for the sentiment classification task and forces the model to use reasoning chains to predict the masked tokens.

To optimize computational efficiency during pretraining, we implement an unpadding technique, where multiple structured examples are concatenated and we use a [SEP] token as a delimiter (Zeng et al., 2022; Portes et al., 2024; Zhang et al., 2024). Each batch contains sequences of up to Lmax, fitting as many complete samples as possible without exceeding the limit.

In our experiments, we pretrain models for 4 epochs with a batch size of 32 and a learning rate of 1 × 10-5 . The optimization is conducted using the AdamW optimizer with a linear learning rate scheduler.

## 4 Dataset

Aspect-based sentiment analysis models have traditionally been trained and evaluated on small, domain-specific datasets, limiting their applicability in real-world, cross-domain scenarios. In response, we constructed a large-scale dataset, ABSA-public, by aggregating 17 publicly available ABSA datasets. A complete list of these sources is provided in Table 5 in the Appendix.

Combining multiple datasets requires careful preprocessing to avoid introducing duplicates or test set leakage. To ensure data quality, we performed thorough cleaning. Duplicate samples, identified by matching text values, were merged by unifying their associated aspect lists. In cases where the same text had conflicting sentiment labels for the same aspect (e.g., positive and negative), we assigned a mixed label to reflect the ambiguity. Additionally, we conducted rigorous checks to identify and remove any data leaks from the training and validation sets.

## 4.1 Upside-Down Synthetic Data Generation

The performance of ABSA models relies heavily on high-quality labeled training samples, which are often costly and labor-intensive to produce. Moreover, developing a robust model capable of handling real-world scenarios requires training data that covers diverse domains and extends beyond the standard polarity categories.

To overcome limitations in data availability, we introduce a novel data generation strategy called upside-down synthetic data generation (UPSD). The proposed approach inverts the traditional ABSA workflow: rather than analyzing existing texts to identify aspect-level sentiments, we begin with predefined aspect-sentiment pairs and use an LLM to generate coherent and realistic texts that reflect those sentiments.

UPSD leverages the generative capabilities of LLMs to produce controllable, sentiment-aligned text. For example, given a set of inputs such as:

battery life: positive

price: negative

customer service: neutral

the LLM is prompted to compose a text that naturally embeds these sentiment polarities in appropriate linguistic context. The UPSD workflow allows practitioners to generate balanced data distributions, target underrepresented aspect-sentiment combinations, or simulate realistic scenarios tailored to specific application domains. Moreover, it provides a flexible framework for producing data with varying tone, formality, or style, further enhancing the adaptability of ABSA systems trained on such data.

The UPSD process involves three key steps: (1) defining a set of aspects and their corresponding target sentiment values, (2) constructing a prompt that communicates these specifications to the LLM, including optional constraints such as tone or length, and (3) generating text in which the specified sentiments are linguistically embedded and clearly associated with the corresponding aspects.

## 4.2 Generating Mixed-Sentiment Data

Using the upside-down approach, we generated a synthetic dataset, ABSA-synth, to complement ABSA-public and address specific gaps-namely, the lack of mixed and unknown sentiment classes.

Table 1: Accuracy of popular LLMs (proprietary and open-source) and Arctic-ABSA models on ABSA-mix, overall sentiments dataset, SemEval14 (restaurants + laptops), FABSA, and SENTFIN. The best result is bolded, and the second best is underlined.

| Model Name           | ABSA-mix             | Overalls             | Lapt14               | Rest14               | Fabsa                | Sentfin              |
|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|
| Closed-source models | Closed-source models | Closed-source models | Closed-source models | Closed-source models | Closed-source models | Closed-source models |
| GPT-4o               | 82.15%               | 73.00%               | 83.36%               | 87.19%               | 77.35%               | 81.20%               |
| Claude 3.5 Sonnet    | 83.65%               | 71.83%               | 83.36%               | 87.90%               | 82.01%               | 84.02%               |
| Open-source models   | Open-source models   | Open-source models   | Open-source models   | Open-source models   | Open-source models   | Open-source models   |
| Mistral Large 2      | 82.77%               | 76.50%               | 80.98%               | 87.54%               | 81.22%               | 81.20%               |
| Llama3.1-405b        | 83.08%               | 73.67%               | 82.41%               | 89.87%               | 82.83%               | 83.61%               |
| Llama3.1-70b         | 81.03%               | 72.33%               | 78.92%               | 85.30%               | 76.42%               | 76.86%               |
| Llama3.1-8b          | 76.65%               | 79.17%               | 73.22%               | 81.09%               | 81.94%               | 62.88%               |
| Llama3.2-3b          | 70.22%               | 79.50%               | 73.38%               | 80.47%               | 91.29%               | 61.57%               |
| Arctic-ABSA models   | Arctic-ABSA models   | Arctic-ABSA models   | Arctic-ABSA models   | Arctic-ABSA models   | Arctic-ABSA models   | Arctic-ABSA models   |
| Encoder              | 91.28%               | 88.17%               | 83.99%               | 89.34%               | 96.45%               | 90.98%               |
| Encoder-thinking     | 91.24%               | 87.67%               | 85.10%               | 89.16%               | 96.42%               | 91.12%               |
| Decoder              | 93.03%               | 89.77%               | 86.05%               | 88.17%               | 96.59%               | 91.53%               |
| Decoder-thinking     | 92.99%               | 90.00%               | 85.10%               | 87.19%               | 97.17%               | 91.12%               |

To ensure both quality and diversity in ABSA-synth, we designed a multi-stage generation pipeline:

1. Domain diversification: Generate a wide range of topical categories across domains (e.g., electronics, hospitality, customer support).
2. Aspect enrichment: For each category, select relevant aspects and augment them with guiding keywords to encourage variety in expression.
3. Controlled generation: Randomly sample aspect-sentiment pairs, including mixed and unknown labels, and compose prompts for the LLM.
4. Stylistic variation: Apply handcrafted persona templates to the prompts to induce diverse styles, tones, and perspectives (Ge et al., 2024).

The above pipeline is an instantiation of the UPSD framework, which allows us to generate text samples that are sentimentally accurate while exhibiting broad lexical and stylistic diversity. The resulting dataset provides valuable coverage of edgecase sentiment classes and significantly enriches the training signal for ABSA models. A visual overview of the generation process is provided in Figure 3 in the Appendix.

## 4.3 Introducing the Unknown Class

Creating samples with the unknown sentiment is comparatively straightforward, as it does not require generating new text but rather assigning an aspect that is absent from the existing text. To introduce this class, we augment 25% of the text samples in our dataset by adding randomly selected aspects labeled with unknown sentiment.

To ensure the correctness of these assignments, we employ LLM-as-a-judge (Li et al., 2025; Gu et al., 2025). Specifically, the LLM is tasked with verifying that the selected aspect is not implicitly or explicitly mentioned in the given text. While naive random sampling from the set of non-explicit aspects might suffice in principle, it risks introducing false negatives by including aspects that are referenced implicitly. The full procedure is described in Algorithm 1 in the Appendix.

## 4.4 SemEval synthetic data

When scaling training data for real-world ABSA applications, we observed that model performance on popular benchmark datasets such as SemEval-2014 can degrade due to subtle differences in data distributions. This issue is particularly pronounced for the neutral sentiment class, which is inconsistently annotated across datasets. In many cases, annotators vary in how they interpret weak or ambiguous expressions of sentiment, leading to a blurred boundary between neutral, positive, and negative labels.

To mitigate this problem and improve performance on the SemEval-2014 dataset, we applied dataset upscaling. This data augmentation strategy generates synthetic samples closely aligned with the linguistic and structural characteristics of the original dataset, while increasing the representation of the neutral sentiment class.

Our upscaling procedure works as follows: we partition the original SemEval-2014 dataset into random batches of 10 samples and prompt an LLM to generate a new text sample for each batch. The prompt is designed to encourage similarity in style, topic, and structure, while explicitly prioritizing the inclusion of neutral sentiment where appropriate. The process is repeated iteratively until the number of generated samples approaches the size of the original dataset. The resulting synthetic dataset, which we refer to as SemEval14-synth, is then post-processed through a cleaning and deduplication step to ensure quality and prevent redundancy.

The complete procedure is described in Algorithm 2 in the Appendix.

## 4.5 Large-scale dataset

Our final dataset, ABSA-mix, combines ABSA-public and ABSA-synth, with unknown sentiment labels added to 25% of text samples. For each augmented sample, the number of unknown aspects is drawn from a uniform distribution U(2, 4). To further enhance model performance on the SemEval-2014 benchmark, we also incorporate the SemEval14-synth dataset into ABSA-mix. A summary of dataset statistics is provided in Table 4 in the Appendix.

## 5 Results

We evaluate our models on a variety of datasets including our ABSA-mix dataset, Overalls (600 uniformly sampled datapoints from a concatenation of IMDB (Maas et al., 2011), SST2 (Socher et al., 2013) and MSAD (Sp1786, 2023) datasets), SemEval14 (Pontiki et al., 2014) (restaurants + laptops), FABSA (Kontonatsios et al., 2023) and SENTFIN (Sinha et al., 2022).

To ensure a fair comparison, we compare our models to popular LLMs trained on diverse corpora rather than specialized ABSA datasets. The results are summarized in Table 1. Our models significantly outperform even LLMs that are orders of magnitude larger.

## 5.1 SemEval14 performance

As SemEval14 remains a popular benchmark for ABSA models, we also evaluate our models on this dataset. In this scenario, we train our models only on the SemEval14 dataset and compare them to the state-of-the-art ABSA models also trained on the SemEval14 dataset. The baselines include a popular encoder-decoder model - Instruct-ABSA-2 (Scaria et al., 2023), an encoder-only model LSAEX-DeBERTa (Yang and Li, 2024) pretrained on a larger text corpus than typical ABSA models, and a reasoning-based model RVISA (Lai et al., 2024) with various Flan-T5 (Chung et al., 2022) backbone sizes.

We also report results for models trained on SemEval14 augmented with SemEval14-synth, which we found generally improves performance for smaller encoder-only models. Adding this synthetic data did not significantly improve decoderonly model performance, so we omit those results for brevity.

Table 2: Arctic-ABSA models accuracy compared to state-of-the-art ABSA models trained only on SemEval14 dataset (restaurants + laptops) with 3 sentiments as output.

| Model                 | Rest14             | Lapt14             |
|-----------------------|--------------------|--------------------|
| Instruct-ABSA-2 200M  | 88.03%             | 83.60%             |
| LSAE-X-DeBERTa 418M   | 90.98%             | 86.46%             |
| Flan-T5+RVISAg 250M   | 89.29%             | 81.82%             |
| Flan-T5+RVISAg 11B    | 91.52%             | 86.68%             |
| Arctic-ABSA models    | Arctic-ABSA models | Arctic-ABSA models |
| Encoder 395M          | 88.35%             | 83.83%             |
| +synth                | 89.34%             | 83.20%             |
| Encoder-thinking 395M | 88.71%             | 83.83%             |
| +synth                | 90.05%             | 85.42%             |
| Decoder 8B            | 91.76%             | 87.16%             |

When trained on the SemEval14 dataset, our models are on par with the state-of-the-art models. Adding thinking mode boosts the performance of the encoder-only model in this lower-resource setting. Also, adding the synthetic data SemEval14synth improves the performance of our encoderonly models and is a promising direction for enlarging the training data in a low-data regime for small models.

Figure 2: Comparison of validation losses of ModernBERT fine-tuned on ABSA-mix dataset and the variant with reasoning injection pretraining. Reasoning injection significantly improves the validation loss and leads to better generalization properties.

<!-- image -->

## 5.2 Reasoning injection

While reasoning injection in encoder-only models may not yield the highest gains in accuracy alone, it offers significant benefits in training efficiency and generalization capability. As shown in Figure 2, the model trained with reasoning injection exhibits a substantially lower and smoother validation loss compared to its baseline counterpart.

We attribute this improvement to the inclusion of structured reasoning information during pretraining, which encourages the encoder to develop a deeper understanding of the relationships between aspects and their corresponding sentiments, as well as the underlying linguistic nuances.

Overall, pretraining encoder models on explicit reasoning traces represents a promising direction for future research and holds potential beyond ABSA, particularly in tasks requiring fine-grained understanding and robust generalization.

## 5.3 Multilingual capabilities

With the recent advancements in multilingual models (Yu et al., 2024; Team, 2025), it has become increasingly important for real-world ABSA systems to support multiple languages effectively. To evaluate the multilingual capabilities of our encoder-only model, we translated the ABSA-mix dataset into six languages: English, French, German, Spanish, Italian, and Polish.

As expected, the model trained solely on English data performs poorly on other languages. However, when trained on the multilingual version of the dataset spanning all six languages, the model demonstrates strong cross-lingual generalization without any degradation in English performance. Remarkably, it achieves consistently high results across all evaluated languages.

To further analyze the emergence of multilingual capabilities, we conducted additional ablation studies. Table 3 presents the results for models trained on English paired with each individual language, as well as on the full multilingual dataset.

Table 3: Arctic-ABSA encoder accuracy evaluated on ABSA-mix and translations. The model was trained on pairs of English + another language and all 6 languages. The encoder achieves strong multilingual performance without compromising accuracy in English.

| Train   |   Accuracy on Language (%) - EN |   Accuracy on Language (%) - FR |   Accuracy on Language (%) - DE |   Accuracy on Language (%) - ES |   Accuracy on Language (%) - IT |   Accuracy on Language (%) - PL |
|---------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|
| All     |                            91.2 |                            89.4 |                            88.7 |                            89.3 |                            89.0 |                            87.6 |
| EN      |                            91.3 |                            64.0 |                            53.2 |                            69.8 |                            56.0 |                            40.0 |
| +FR     |                            91.3 |                            89.8 |                            71.4 |                            82.9 |                            79.3 |                            51.6 |
| +DE     |                            91.2 |                            83.0 |                            88.0 |                            82.2 |                            76.8 |                            61.8 |
| +ES     |                            85.3 |                            56.9 |                            45.4 |                            81.3 |                            56.0 |                            37.5 |
| +IT     |                            91.2 |                            83.2 |                            70.9 |                            84.1 |                            89.0 |                            58.0 |
| +PL     |                            91.3 |                            80.6 |                            66.6 |                            80.5 |                            74.4 |                            86.7 |

A particularly interesting observation is the emergence of cross-lingual capabilities even when the model is not explicitly trained on certain target languages. For example, training the model on just English and Italian significantly boosts its performance on languages such as French, German, and Polish. This highlights the model's strong ability to generalize across linguistic boundaries.

All experiments were conducted using the same set of hyperparameters, as detailed in Section 3, further underscoring the robustness and generalization capacity of the approach.

## 6 Conclusion

In this work, we addressed several common limitations in aspect-based sentiment analysis, including the reliance on small, domain-specific datasets and a predominant focus on English-only models. We introduced a suite of decoder-only and encoderonly models that significantly outperform widely used LLMs across multiple domains, while being far more efficient and cost-effective, making them suitable for real-world deployment.

We further demonstrated that multilingual ABSA is both feasible and effective. By translating datasets into other languages, our models retain strong performance, highlighting the potential for broad cross-lingual applicability. Additionally, our models are capable not only of performing finegrained ABSA but also of predicting the overall sentiment of a given text, making them versatile for various sentiment analysis tasks.

Finally, we proposed a novel reasoning injection technique for encoder-only models, which shows strong promise for pretraining more powerful encoders. We believe this approach could establish a new standard in encoder pretraining and warrants further exploration beyond the scope of ABSA tasks.

## 7 Acknowledgments

The authors would like to thank Mateusz Chili´nski, Luke Merrick, Łukasz Borchmann, and Puxuan Yu for their valuable review and constructive suggestions on this paper. We are also very grateful to Tomasz Stanisławek, Jessie Félix, Paweł Pollak, and Łukasz Duhr for their essential engineering work and support for the project.

## References

[Anthropic. 2024. Claude 3.5 sonnet.](https://www.anthropic.com/news/claude-3-5-sonnet)

Jeremy Barnes, Roman Klinger, and Sabine Schulte im Walde. 2018. Bilingual sentiment embeddings: Joint projection of sentiment across languages. In Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 2483-2493, Melbourne, Australia. Association for Computational Linguistics.

Nicolas Boizard, Hippolyte Gisserot-Boukhlef, Duarte M. Alves, André Martins, Ayoub Hammal, Caio Corro, Céline Hudelot, Emmanuel Malherbe, Etienne Malaboeuf, Fanny Jourdan, Gabriel Hautreux, João Alves, Kevin El-Haddad, Manuel Faysse, Maxime Peyrard, Nuno M. Guerreiro, Patrick Fernandes, Ricardo Rei, and Pierre Colombo. 2025. Eurobert: Scaling multilingual encoders for european languages. Preprint, arXiv:2503.05500.

Lola Le Breton, Quentin Fournier, Mariam El Mezouar, and Sarath Chandar. 2025. NeoBERT: A Next-Generation BERT. arXiv preprint. ArXiv:2502.19587 [cs].

Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan, Rewon Child, Aditya Ramesh, Daniel M. Ziegler, Jeffrey Wu, Clemens Winter, Christopher Hesse, Mark Chen, Eric Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess, Jack Clark, Christopher Berner, Sam McCandlish, Alec Radford, Ilya Sutskever, and Dario Amodei. 2020. Language models are few-shot learners. Preprint, arXiv:2005.14165.

Hyung Won Chung, Le Hou, Shayne Longpre, Barret Zoph, Yi Tay, William Fedus, Yunxuan Li, Xuezhi Wang, Mostafa Dehghani, Siddhartha Brahma, Albert Webson, Shixiang Shane Gu, Zhuyun Dai, Mirac Suzgun, Xinyun Chen, Aakanksha Chowdhery, Alex Castro-Ros, Marie Pellat, Kevin Robinson, Dasha Valter, Sharan Narang, Gaurav Mishra, Adams Yu, Vincent Zhao, Yanping Huang, Andrew Dai, Hongkun Yu, Slav Petrov, Ed H. Chi, Jeff Dean, Jacob Devlin, Adam Roberts, Denny Zhou, Quoc V. Le, and Jason Wei. 2022. Scaling instruction-finetuned language models. Preprint, arXiv:2210.11416.

Alexis Conneau, Kartikay Khandelwal, Naman Goyal, Vishrav Chaudhary, Guillaume Wenzek, Francisco Guzmán, Edouard Grave, Myle Ott, Luke Zettlemoyer, and Veselin Stoyanov. 2020. Unsupervised cross-lingual representation learning at scale. In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics, pages 8440-8451, Online. Association for Computational Linguistics.

Yuntian Deng, Kiran Prasad, Roland Fernandez, Paul Smolensky, Vishrav Chaudhary, and Stuart Shieber. 2023. Implicit Chain of Thought Reasoning via Knowledge Distillation. arXiv preprint. ArXiv:2311.01460 [cs].

Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019a. Bert: Pre-training of deep bidirectional transformers for language understanding. Preprint, arXiv:1810.04805.

Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019b. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. arXiv preprint. ArXiv:1810.04805 [cs].

Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Amy Yang, Angela Fan, et al. 2024. The Llama 3 Herd of Models. arXiv preprint. ArXiv:2407.21783 [cs].

Hao Fei, Bobo Li, Qian Liu, Lidong Bing, Fei Li, and Tat-Seng Chua. 2023. Reasoning Implicit Sentiment with Chain-of-Thought Prompting. arXiv preprint. ArXiv:2305.11255 [cs].

Steven Y. Feng, Varun Gangal, Jason Wei, Sarath Chandar, Soroush Vosoughi, Teruko Mitamura, and Eduard Hovy. 2021. A survey of data augmentation approaches for NLP. In Findings of the Association for Computational Linguistics: ACL-IJCNLP 2021, pages 968-988, Online. Association for Computational Linguistics.

- Robert J Gallo, Michael Baiocchi, Thomas R Savage, and Jonathan H Chen. 2024. Establishing best practices in large language model research: an application to repeat prompting. Journal of the American Medical Informatics Association, 32(2):386-390.
- Tao Ge, Xin Chan, Xiaoyang Wang, Dian Yu, Haitao Mi, and Dong Yu. 2024. Scaling Synthetic Data Creation with 1,000,000,000 Personas. arXiv preprint. ArXiv:2406.20094 [cs].
- Jiawei Gu, Xuhui Jiang, Zhichao Shi, Hexiang Tan, Xuehao Zhai, Chengjin Xu, Wei Li, Yinghan Shen, Shengjie Ma, Honghao Liu, Saizhuo Wang, Kun Zhang, Yuanzhuo Wang, Wen Gao, Lionel Ni, and Jian Guo. 2025. A survey on llm-as-a-judge. Preprint, arXiv:2411.15594.
- Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Ruoyu Zhang, Runxin Xu, Qihao Zhu, Shirong Ma, Peiyi Wang, Xiao Bi, et al. 2025. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning. arXiv preprint. ArXiv:2501.12948 [cs].
- Shibo Hao, Sainbayar Sukhbaatar, DiJia Su, Xian Li, Zhiting Hu, Jason Weston, and Yuandong Tian. 2024. Training Large Language Models to Reason in a Continuous Latent Space. arXiv preprint. ArXiv:2412.06769 [cs].
- Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen, et al. 2022. Lora: Low-rank adaptation of large language models. ICLR, 1(2):3.
- Georgios Kontonatsios, Jordan Clive, Georgia Harrison, Thomas Metcalfe, Patrycja Sliwiak, Hassan Tahir, and Aji Ghose. 2023. FABSA: An aspect-based sentiment analysis dataset of user reviews. Neurocomputing, 562:126867.
- Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao Zhang, and Ion Stoica. 2023. Efficient memory management for large language model serving with pagedattention. Preprint, arXiv:2309.06180.
- Wenna Lai, Haoran Xie, Guandong Xu, and Qing Li. 2024. RVISA: Reasoning and Verification for Implicit Sentiment Analysis. arXiv preprint. ArXiv:2407.02340 [cs].
- Dawei Li, Bohan Jiang, Liangjie Huang, Alimohammad Beigi, Chengshuai Zhao, Zhen Tan, Amrita Bhattacharjee, Yuxuan Jiang, Canyu Chen, Tianhao Wu, Kai Shu, Lu Cheng, and Huan Liu. 2025. From generation to judgment: Opportunities and challenges of llm-as-a-judge. Preprint, arXiv:2411.16594.
- Zhengyan Li, Yicheng Zou, Chong Zhang, Qi Zhang, and Zhongyu Wei. 2021. Learning implicit sentiment in aspect-based sentiment analysis with supervised contrastive pre-training. In Conference on Empirical Methods in Natural Language Processing.
- Zhuoyan Li, Hangxiao Zhu, Zhuoran Lu, and Ming Yin. 2023. Synthetic data generation with large language models for text classification: Potential and limitations. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 10443-10461, Singapore. Association for Computational Linguistics.
- Ilya Loshchilov and Frank Hutter. 2019. Decoupled weight decay regularization. Preprint, arXiv:1711.05101.
- Andrew L. Maas, Raymond E. Daly, Peter T. Pham, Dan Huang, Andrew Y. Ng, and Christopher Potts. 2011. Learning Word Vectors for Sentiment Analysis. In Proceedings of the 49th Annual Meeting of the Association for Computational Linguistics: Human Language Technologies, pages 142-150, Portland, Oregon, USA. Association for Computational Linguistics.
- Mistral AI. 2024. Mistral Large 2: latest model release. https://mistral.ai/news/ mistral-large-2407.
- OpenAI. 2024. GPT-4 Technical Report. arXiv preprint. ArXiv:2303.08774 [cs].
- OpenAI et al. 2024. Openai o1 system card. Preprint, arXiv:2412.16720.
- Jihong Ouyang, Zhiyao Yang, Silong Liang, Bing Wang, Yimeng Wang, and Ximing Li. 2023. Aspect-based sentiment analysis with explicit sentiment augmentations. Preprint, arXiv:2312.10961.
- Maria Pontiki, Dimitris Galanis, John Pavlopoulos, Harris Papageorgiou, Ion Androutsopoulos, and Suresh Manandhar. 2014. SemEval-2014 Task 4: Aspect Based Sentiment Analysis. In Proceedings of the 8th International Workshop on Semantic Evaluation (SemEval 2014), pages 27-35, Dublin, Ireland. Association for Computational Linguistics.
- Jacob Portes, Alex Trott, Sam Havens, Daniel King, Abhinav Venigalla, Moin Nadeem, Nikhil Sardana, Daya Khudia, and Jonathan Frankle. 2024. Mosaicbert: A bidirectional encoder optimized for fast pretraining. Preprint, arXiv:2312.17482.
- Qwen, :, An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, Huan Lin, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Yang, Jiaxi Yang, Jingren Zhou, Junyang Lin, Kai Dang, Keming Lu, Keqin Bao, Kexin Yang, Le Yu, Mei Li, Mingfeng Xue, Pei Zhang, Qin Zhu, Rui Men, Runji Lin, Tianhao Li, Tianyi Tang, Tingyu Xia, Xingzhang Ren, Xuancheng Ren, Yang Fan, Yang Su, Yichang Zhang, Yu Wan, Yuqiong Liu, Zeyu Cui, Zhenru Zhang, and Zihan Qiu. 2025. Qwen2.5 technical report. Preprint, arXiv:2412.15115.
- Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and Peter J. Liu. 2023. Exploring the limits

[of transfer learning with a unified text-to-text transformer. Preprint, arXiv:1910.10683.](https://arxiv.org/abs/1910.10683)

Alexander Rietzler, Sebastian Stabinger, Paul Opitz, and Stefan Engl. 2020. Adapt or get left behind: Domain adaptation through BERT language model finetuning for aspect-target sentiment classification. In Proceedings of the Twelfth Language Resources and Evaluation Conference, pages 4933-4941, Marseille, France. European Language Resources Association.

Kevin Scaria, Himanshu Gupta, Siddharth Goyal, Saurabh Arjun Sawant, Swaroop Mishra, and Chitta Baral. 2023. InstructABSA: Instruction Learning for Aspect Based Sentiment Analysis. arXiv preprint. ArXiv:2302.08624 [cs].

Paul F. Simmering and Paavo Huoviala. 2023. Large language models for aspect-based sentiment analysis. Preprint, arXiv:2310.18025.

Ankur Sinha, Satishwar Kedas, Rishu Kumar, and Pekka Malo. 2022. SEntFiN 1.0: Entity-Aware Sentiment Analysis for Financial News. Journal of the Association for Information Science and Technology, 73(9):1314-1335. ArXiv:2305.12257 [cs].

Jakub Šmíd, Pavel Priban, and Pavel Kral. 2024. LLaMA-based models for aspect-based sentiment analysis. In Proceedings of the 14th Workshop on Computational Approaches to Subjectivity, Sentiment, &amp; Social Media Analysis, pages 63-70, Bangkok, Thailand. Association for Computational Linguistics.

Richard Socher, A. Perelygin, J.Y. Wu, J. Chuang, C.D. Manning, A.Y. Ng, and C. Potts. 2013. Recursive deep models for semantic compositionality over a sentiment treebank. EMNLP, 1631:1631-1642.

Sp1786. 2023. Multiclass sentiment analysis dataset. Hugging Face Dataset.

Gemma Team. 2025. Gemma 3.

Kai Wang, Weizhou Shen, Yunyi Yang, Xiaojun Quan, and Rui Wang. 2020. Relational graph attention network for aspect-based sentiment analysis. In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics, pages 3229-3238, Online. Association for Computational Linguistics.

Yizhong Wang, Yeganeh Kordi, Swaroop Mishra, Alisa Liu, Noah A. Smith, Daniel Khashabi, and Hannaneh Hajishirzi. 2023. Self-Instruct: Aligning Language Models with Self-Generated Instructions. arXiv preprint. ArXiv:2212.10560 [cs].

Benjamin Warner, Antoine Chaffin, Benjamin Clavié, Orion Weller, Oskar Hallström, Said Taghadouini, Alexis Gallagher, Raja Biswas, Faisal Ladhak, Tom Aarsen, Nathan Cooper, Griffin Adams, Jeremy Howard, and Iacopo Poli. 2024. Smarter, Better, Faster, Longer: A Modern Bidirectional Encoder for Fast, Memory Efficient, and Long Context Finetuning and Inference. arXiv preprint. ArXiv:2412.13663 [cs].

Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed Chi, Quoc Le, and Denny Zhou. 2023. Chain-of-thought prompting elicits reasoning in large language models. Preprint, arXiv:2201.11903.

Brandon T Willard and Rémi Louf. 2023. Efficient guided generation for llms. arXiv preprint arXiv:2307.09702.

Heng Yang and Ke Li. 2024. Lsa: Modeling aspect sentiment coherency via local sentiment aggregation. Preprint, arXiv:2110.08604.

Jiacheng Ye, Jiahui Gao, Qintong Li, Hang Xu, Jiangtao Feng, Zhiyong Wu, Tao Yu, and Lingpeng Kong. 2022. ZeroGen: Efficient zero-shot learning via dataset generation. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, pages 11653-11669, Abu Dhabi, United Arab Emirates. Association for Computational Linguistics.

Puxuan Yu, Luke Merrick, Gaurav Nuti, and Daniel Campos. 2024. Arctic-embed 2.0: Multilingual retrieval without compromise. Preprint, arXiv:2412.04506.

Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D. Goodman. 2022. Star: Bootstrapping reasoning with reasoning. Preprint, arXiv:2203.14465.

Jinle Zeng, Min Li, Zhihua Wu, Jiaqi Liu, Yuang Liu, Dianhai Yu, and Yanjun Ma. 2022. Boosting distributed training performance of the unpadded bert model. Preprint, arXiv:2208.08124.

Xin Zhang, Yanzhao Zhang, Dingkun Long, Wen Xie, Ziqi Dai, Jialong Tang, Huan Lin, Baosong Yang, Pengjun Xie, Fei Huang, Meishan Zhang, Wenjie Li, and Min Zhang. 2024. mGTE: Generalized longcontext text representation and reranking models for multilingual text retrieval. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track, pages 1393-1412, Miami, Florida, US. Association for Computational Linguistics.

## 8 Appendix

## 8.1 Limitations

Although we created a powerful collection of models for real-life aspect-based sentiment analysis, there are still some limitations. When analyzing model predictions, we observed that dataset labeling is often inconsistent. In particular, when expressing weak emotions, annotators frequently confuse neutral sentiment with positive or negative. This is often due to short texts that lack broader contextual information.

The next generation of real-life ABSA systems could greatly benefit from including more context and modalities. Human sentiment is inherently complex, and text may not always reflect a person's true feelings.

Figure 3: Upside-down generation process of synthetic data. We extensively use a corpus of seed data with 46 categories (created manually and using LLMs), 1832 aspects, and 3463 keywords (both generated using LLMs). The difference between aspects and keywords is the following: aspects are used as labels in predictions and are often general, whereas keywords only guide the generation process for better diversity and are much more descriptive. 18 handcrafted styles additionally improve the diversity of the generated data.

<!-- image -->

Moreover, the most popular ABSA datasets typically consist only of short texts, and the performance of our model on long sequences is not guaranteed. The longest examples were in the 2048 token range.

## 8.2 Dataset Details

We used a concatenation of 17 publicly available datasets to train our models. All the sources with the number of samples and domains are listed in Table 5. In total, ABSA-mix spans 92 distinct domains.

Concatenation of the datasets must be done carefully. Not only did we observe some leaks with the SemEval14 dataset (which we removed), but also many inconsistencies that required meticulous and time-consuming cleaning. Also, the differences in the distributions of data in the datasets might be pronounced in some cases as we found out that training on MAMS datasets degraded the performance of the encoder-only model on SemEval14 (restaurants).

The difference in performance was also observed in the decoder-only model, however it was not as pronounced as in the encoder-only model. Therefore, when we report the results in Table 1, we do not include the MAMS datasets in the training of the encoder-only model (they are, however, included in the evaluation on ABSA-mix dataset).

In Table 4 we report the statistics of the datasets we created, alongside SemEval14 for comparison. Adding the synthetic data was very important to unlock the potential of the models to work on the mixed and unknown sentiments.

## 8.3 Synthetic Dataset Details

We created 3 different algorithms for the creation of various synthetic datasets discussed in Section 4. In this section, we provide more details about the algorithms.

## 8.3.1 Mixed sentiment

As the collection of public datasets contained only 720 mixed sentiment polarities (created mostly due to merging the same text with conflicting aspects), the creation of synthetic data with mixed sentiment was crucial for the performance of our models. The details of our upside-down approach are presented in Figure 3.

Thanks to leveraging a seed corpus of categories, aspects, keywords, and style personas, we could create a high-quality, very diverse dataset. Not only

Table 4: Statistics (number of text samples, unique aspects, and 5 sentiments) for train splits of: SemEval14 (restaurants + laptops) dataset (Pontiki et al., 2014), our synthetic variant of SemEval14, selected collection of public datasets (ABSA-public), and our synthetic data (ABSA-synth). Our datasets are more than 20 times bigger than the popular SemEval14.

| Dataset         |   #Samples |   #Unique aspects |   #Pos |   #Neg |   #Neu |   #Mixed |   #Unk |
|-----------------|------------|-------------------|--------|--------|--------|----------|--------|
| SemEval14       |       3421 |              2136 |   3105 |   1615 |   1070 |        0 |      0 |
| SemEval14-synth |       3368 |               836 |   3103 |   2090 |   3963 |        0 |      0 |
| ABSA-public     |      63013 |             21819 |  63949 |  34634 |  20801 |      720 |  18845 |
| ABSA-synth      |      19503 |              1638 |  13679 |  13022 |  13217 |    18279 |   7721 |

## Algorithm 1 Generate Unknown Aspect Samples

- 1: Input: DataFrame df, LLM model, p = 0.25 - probability which data points to modify, a = 2 min number of unknown aspects, b = 4 max number of unknown aspects
- 2: Output: Modified DataFrame
- 3: Calculate a set U of all unique aspects from df (allowed aspects)
- 4: for each row in df do
- 5: r ∼ Uniform(0, 1) 6: # Modify only part of the dataframe 7: if r &gt; p then 8: continue 9: end if 10: 11: # Select a random number of aspects 12: n ∼ Uniform{a, . . . , b} 13: B ← Set of aspects from data point 14: A ← U - B 15: C ← Randomly select n elements from A 16: 17: # Construct prompt using row data, C, n 18: prompt ← create\_prompt(row data, C, n) 19: result ← LLM(prompt) 20: if result is valid then 21: Add result to row data 22: end if 23: end for

explicitly prompting the LLM to focus more on the neutral sentiment, we were able to increase the proportions.

We increased the temperature to 0.3 and decreased top\_p to 0.95 to make sure the LLM generates more diverse samples. In all other cases, we used the temperature with a value of 0 as we controlled the diversity with our seed corpus and the tasks were more difficult.

did it unlock the potential of the models to work on the mixed sentiment, but it also increased the variety of data samples.

When prompting the LLMs, we used few-shot prompting with CoT examples. Interestingly, Chain of Thought was necessary for the LLM to understand the mixed sentiment. Without it, the LLM frequently generated mixed sentiment at the overall level rather than the aspect level. Adding CoT examples and outputting the reasoning chain as well solved the problem and enabled the correct generation process.

## 8.3.2 Unknown sentiment

Algorithm 1 describes the process of adding the unknown sentiment to the dataset. By its nature, the unknown sentiment did not require generating new text; instead, we added unknown aspects to existing data. We decided not to add the unknown aspects to all samples and only add them to randomly selected 25% of our data.

Thanks to adding it to our synthetic dataset, we achieved a scenario where the model sees various combinations of text and aspects, which is especially important for the decoder-only model, which accepts the list of aspects as input. When generating the unknown aspects, we used a random number of aspects between 2 and 4 (uniformly sampled) to ensure diversity.

## 8.3.3 SemEval14-synth

Algorithm 2 describes the process of generating the synthetic data for the SemEval14 dataset. When generating the synthetic data, the LLM was prompted to generate samples with a similar structure as the given batch of 10 samples while also prioritizing the neutral sentiment.

As can be seen in Table 4, the most common class in the SemEval14-synth dataset is in fact the neutral sentiment with 3963 samples compared to only 1070 in the original SemEval14 dataset. By Algorithm 2 Upscale SemEval14 dataset with synthetic data

- 1: Input: DataFrame df with SemEval14 data, LLM model, b = 10 batch size, LLM gener-

```
ation parameters t = 0.3 - temperature and top_p = 0.95 2: Output: New DataFrame 3: new_df = empty DataFrame 4: while len(new_df) < len(df) do 5: df = shuffle(df) 6: for i in range(0, len(df), b) do 7: batch = df[i:i + b] 8: prompt = create_prompt(batch) 9: result = LLM(prompt, t, top_p) 10: if result is valid then 11: add result to new_df 12: end if 13: end for 14: end while 15: remove duplicates from new_df
```

## 8.4 LLM evaluation

We compared our models to popular LLMs both proprietary: GPT-4o (OpenAI, 2024), Claude Sonnet 3.5 (Anthropic, 2024) and open-source with various sizes: Mistral Large 2 (Mistral AI, 2024), Llama3.1-405b, Llama3.1-70b, Llama3.1-8b, Llama3.2-3b (Dubey et al., 2024). In our benchmark, we used the same set of generation parameters: temperature 0 and topp = 1 with the prompt presented in Figure 4.

The smallest models (8b and 3b) were accessed via vLLM (Kwon et al., 2023) with Outlines (Willard and Louf, 2023) backend to ensure the correct JSON output format. Larger models were accessed using external APIs without JSON mode as they were capable of correctly outputting the JSON format more than 99.8% of the time.

We also conducted experiments with few-shot examples (3 examples) and CoT prompting. The LLM results were comparable to the zero-shot setup.

In Table 1, the LLMs were prompted using the prompt with 5 possible output sentiments, as our models were also trained to predict 5 possible sentiment polarities, even when the testing datasets only had 3 possible values. The only exception is Table 2 where all the models were trained and evaluated only on 3 sentiment polarities.

When evaluating LLMs on ABSA-mix and Overalls dataset, we slightly modified the prompt to specify that the &lt;overall sentiment&gt; aspect should be interpreted as the overall sentiment of the text. However, the LLMs were very robust and even without the modification in the prompt, the results were very similar, indicating good instructionfollowing and understanding capabilities.

Figure 4: Prompt used for evaluation of the LLMs. We specify the different possible sentiments and inject text and aspects to be analyzed by the model. Additional repetitions of the JSON format improved the instruction following capabilities (Gallo et al., 2024).

<!-- image -->

| Dataset                                                               | Domains                       |   #samples |
|-----------------------------------------------------------------------|-------------------------------|------------|
| eastwind/semeval-2016-absa-reviews-english-translated-stanford-alpaca | Arabic hotel reviews          |       4410 |
| Alpaca69B/reviews_appstore_all_absa                                   | appstore reviews              |       2082 |
| SENTFIN                                                               | financial                     |       8554 |
| SilvioLima/absa (DMASTE split)                                        | 8 domains                     |       6029 |
| VocabVictor/acl2014_absa_twitter                                      | Twitter posts                 |       6240 |
| jordiclive/FABSA                                                      | customer reviews              |       7573 |
| jordiclive/OATS-ABSA                                                  | Amazon, Coursera, TripAdvisor |       3962 |
| omymble/amazon-books-reviews-absa                                     | book reviews                  |        286 |
| SemEval_14_laptops                                                    | laptops                       |       1476 |
| SemEval_14_restaurants                                                | restaurants                   |       2014 |
| SemEval_15_restaurants                                                | restaurants                   |        217 |
| Ssemeval_16_restaurants                                               | restaurants                   |        401 |
| siat-nlp/MAMS-for-ABSA/MAMS-ACSA                                      | Citysearch New York           |       3078 |
| siat-nlp/MAMS-for-ABSA/MAMS-ATSA                                      | Citysearch New York           |       1695 |
| stanfordnlp/imdb                                                      | movie reviews                 |       4998 |
| stanfordnlp/sst2                                                      | movie reviews                 |       4998 |
| Sp1786/multiclass-sentiment-analysis-dataset                          | various                       |       5000 |
| SemEval14-synth                                                       | restaurants, laptops          |       3368 |
| ABSA-synth                                                            | 46 domains                    |      19503 |

Table 5: Public datasets and our synthetic data used in ABSA-mix training dataset alongside the statistics: number of text samples and the domains. Almost all the datasets were taken from HuggingFace. The exceptions are SemEval datasets that were downloaded from the InstructABSA GitHub repository to ensure the correct benchmarking, and FABSA downloaded from the official GitHub repository. A number of samples might differ from the original datasets, as we meticulously cleaned the data and merged the same text sample from different sources into one data point with one source value.
