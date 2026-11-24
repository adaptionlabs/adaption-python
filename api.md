# Datasets

Types:

```python
from adaption.types import (
    Dataset,
    DatasetCreateResponse,
    DatasetListResponse,
    DatasetDeleteResponse,
    DatasetAdaptResponse,
    DatasetAugmentResponse,
    DatasetExtendTrajectoriesResponse,
    DatasetGetBestLaunchConfigResponse,
    DatasetGetEvaluationResponse,
    DatasetGetExportLinksResponse,
    DatasetGetPreprocessingCreditsResponse,
    DatasetGetStatusResponse,
    DatasetInventResponse,
    DatasetInventDomainsResponse,
    DatasetLaunchPreprocessingResponse,
    DatasetLocalizeResponse,
    DatasetPublishResponse,
    DatasetRunResponse,
    DatasetTranslateResponse,
)
```

Methods:

- <code title="post /api/v1/datasets">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">create</a>(\*\*<a href="src/adaption/types/dataset_create_params.py">params</a>) -> <a href="./src/adaption/types/dataset_create_response.py">DatasetCreateResponse</a></code>
- <code title="get /api/v1/datasets">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">list</a>(\*\*<a href="src/adaption/types/dataset_list_params.py">params</a>) -> <a href="./src/adaption/types/dataset_list_response.py">SyncCursor[DatasetListResponse]</a></code>
- <code title="delete /api/v1/datasets/{dataset_id}">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">delete</a>(dataset_id) -> <a href="./src/adaption/types/dataset_delete_response.py">DatasetDeleteResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/adapt">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">adapt</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_adapt_params.py">params</a>) -> <a href="./src/adaption/types/dataset_adapt_response.py">DatasetAdaptResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/augment">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">augment</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_augment_params.py">params</a>) -> <a href="./src/adaption/types/dataset_augment_response.py">DatasetAugmentResponse</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/download">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">download</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_download_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="post /api/v1/datasets/{dataset_id}/extend-trajectories">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">extend_trajectories</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_extend_trajectories_params.py">params</a>) -> <a href="./src/adaption/types/dataset_extend_trajectories_response.py">DatasetExtendTrajectoriesResponse</a></code>
- <code title="get /api/v1/datasets/{dataset_id}">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">get</a>(dataset_id) -> <a href="./src/adaption/types/dataset.py">Dataset</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/finetune/best-launch-config">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">get_best_launch_config</a>(dataset_id) -> <a href="./src/adaption/types/dataset_get_best_launch_config_response.py">DatasetGetBestLaunchConfigResponse</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/evaluation">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">get_evaluation</a>(dataset_id) -> <a href="./src/adaption/types/dataset_get_evaluation_response.py">DatasetGetEvaluationResponse</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/export-links">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">get_export_links</a>(dataset_id) -> <a href="./src/adaption/types/dataset_get_export_links_response.py">DatasetGetExportLinksResponse</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/preprocessing-credits">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">get_preprocessing_credits</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_get_preprocessing_credits_params.py">params</a>) -> <a href="./src/adaption/types/dataset_get_preprocessing_credits_response.py">DatasetGetPreprocessingCreditsResponse</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/status">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">get_status</a>(dataset_id) -> <a href="./src/adaption/types/dataset_get_status_response.py">DatasetGetStatusResponse</a></code>
- <code title="post /api/v1/datasets/invent">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">invent</a>(\*\*<a href="src/adaption/types/dataset_invent_params.py">params</a>) -> <a href="./src/adaption/types/dataset_invent_response.py">DatasetInventResponse</a></code>
- <code title="get /api/v1/datasets/invent/domains">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">invent_domains</a>() -> <a href="./src/adaption/types/dataset_invent_domains_response.py">DatasetInventDomainsResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/launch-preprocessing">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">launch_preprocessing</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_launch_preprocessing_params.py">params</a>) -> <a href="./src/adaption/types/dataset_launch_preprocessing_response.py">DatasetLaunchPreprocessingResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/localize">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">localize</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_localize_params.py">params</a>) -> <a href="./src/adaption/types/dataset_localize_response.py">DatasetLocalizeResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/publish">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">publish</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_publish_params.py">params</a>) -> <a href="./src/adaption/types/dataset_publish_response.py">DatasetPublishResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/run">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">run</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_run_params.py">params</a>) -> <a href="./src/adaption/types/dataset_run_response.py">DatasetRunResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/translate">client.datasets.<a href="./src/adaption/resources/datasets/datasets.py">translate</a>(dataset_id, \*\*<a href="src/adaption/types/dataset_translate_params.py">params</a>) -> <a href="./src/adaption/types/dataset_translate_response.py">DatasetTranslateResponse</a></code>

## Upload

Types:

```python
from adaption.types.datasets import (
    UploadCompleteResponse,
    UploadCompleteBatchResponse,
    UploadCompleteByIDResponse,
    UploadInitiateResponse,
    UploadInitiateBatchResponse,
)
```

Methods:

- <code title="post /api/v1/datasets/upload/complete">client.datasets.upload.<a href="./src/adaption/resources/datasets/upload.py">complete</a>(\*\*<a href="src/adaption/types/datasets/upload_complete_params.py">params</a>) -> <a href="./src/adaption/types/datasets/upload_complete_response.py">UploadCompleteResponse</a></code>
- <code title="post /api/v1/datasets/upload/complete-batch">client.datasets.upload.<a href="./src/adaption/resources/datasets/upload.py">complete_batch</a>(\*\*<a href="src/adaption/types/datasets/upload_complete_batch_params.py">params</a>) -> <a href="./src/adaption/types/datasets/upload_complete_batch_response.py">UploadCompleteBatchResponse</a></code>
- <code title="post /api/v1/datasets/{dataset_id}/upload/complete">client.datasets.upload.<a href="./src/adaption/resources/datasets/upload.py">complete_by_id</a>(dataset_id, \*\*<a href="src/adaption/types/datasets/upload_complete_by_id_params.py">params</a>) -> <a href="./src/adaption/types/datasets/upload_complete_by_id_response.py">UploadCompleteByIDResponse</a></code>
- <code title="post /api/v1/datasets/upload/initiate">client.datasets.upload.<a href="./src/adaption/resources/datasets/upload.py">initiate</a>(\*\*<a href="src/adaption/types/datasets/upload_initiate_params.py">params</a>) -> <a href="./src/adaption/types/datasets/upload_initiate_response.py">UploadInitiateResponse</a></code>
- <code title="post /api/v1/datasets/upload/initiate-batch">client.datasets.upload.<a href="./src/adaption/resources/datasets/upload.py">initiate_batch</a>(\*\*<a href="src/adaption/types/datasets/upload_initiate_batch_params.py">params</a>) -> <a href="./src/adaption/types/datasets/upload_initiate_batch_response.py">UploadInitiateBatchResponse</a></code>

## Combine

Types:

```python
from adaption.types.datasets import CombineCreateResponse, CombineValidateResponse
```

Methods:

- <code title="post /api/v1/datasets/combine">client.datasets.combine.<a href="./src/adaption/resources/datasets/combine.py">create</a>(\*\*<a href="src/adaption/types/datasets/combine_create_params.py">params</a>) -> <a href="./src/adaption/types/datasets/combine_create_response.py">CombineCreateResponse</a></code>
- <code title="post /api/v1/datasets/combine/validate">client.datasets.combine.<a href="./src/adaption/resources/datasets/combine.py">validate</a>(\*\*<a href="src/adaption/types/datasets/combine_validate_params.py">params</a>) -> <a href="./src/adaption/types/datasets/combine_validate_response.py">CombineValidateResponse</a></code>

## CustomEvals

Types:

```python
from adaption.types.datasets import CustomEval, CustomEvalListResponse
```

Methods:

- <code title="post /api/v1/datasets/{dataset_id}/custom-evals">client.datasets.custom_evals.<a href="./src/adaption/resources/datasets/custom_evals.py">create</a>(dataset_id, \*\*<a href="src/adaption/types/datasets/custom_eval_create_params.py">params</a>) -> <a href="./src/adaption/types/datasets/custom_eval.py">CustomEval</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/custom-evals">client.datasets.custom_evals.<a href="./src/adaption/resources/datasets/custom_evals.py">list</a>(dataset_id) -> <a href="./src/adaption/types/datasets/custom_eval_list_response.py">CustomEvalListResponse</a></code>
- <code title="get /api/v1/datasets/{dataset_id}/custom-evals/{custom_eval_id}">client.datasets.custom_evals.<a href="./src/adaption/resources/datasets/custom_evals.py">get</a>(custom_eval_id, \*, dataset_id) -> <a href="./src/adaption/types/datasets/custom_eval.py">CustomEval</a></code>

# Autoscientist

Types:

```python
from adaption.types import (
    AutoscientistRun,
    AutoscientistListModelsResponse,
    AutoscientistRecommendHyperparamsResponse,
)
```

Methods:

- <code title="post /api/v1/autoscientist">client.autoscientist.<a href="./src/adaption/resources/autoscientist.py">create</a>(\*\*<a href="src/adaption/types/autoscientist_create_params.py">params</a>) -> <a href="./src/adaption/types/autoscientist_run.py">AutoscientistRun</a></code>
- <code title="get /api/v1/autoscientist">client.autoscientist.<a href="./src/adaption/resources/autoscientist.py">list</a>(\*\*<a href="src/adaption/types/autoscientist_list_params.py">params</a>) -> <a href="./src/adaption/types/autoscientist_run.py">SyncCursorRuns[AutoscientistRun]</a></code>
- <code title="post /api/v1/autoscientist/{experiment_id}/cancel">client.autoscientist.<a href="./src/adaption/resources/autoscientist.py">cancel</a>(experiment_id) -> <a href="./src/adaption/types/autoscientist_run.py">AutoscientistRun</a></code>
- <code title="get /api/v1/autoscientist/{experiment_id}/download">client.autoscientist.<a href="./src/adaption/resources/autoscientist.py">download</a>(experiment_id) -> BinaryAPIResponse</code>
- <code title="get /api/v1/autoscientist/{experiment_id}">client.autoscientist.<a href="./src/adaption/resources/autoscientist.py">get</a>(experiment_id) -> <a href="./src/adaption/types/autoscientist_run.py">AutoscientistRun</a></code>
- <code title="get /api/v1/autoscientist/models">client.autoscientist.<a href="./src/adaption/resources/autoscientist.py">list_models</a>() -> <a href="./src/adaption/types/autoscientist_list_models_response.py">AutoscientistListModelsResponse</a></code>
- <code title="post /api/v1/autoscientist/recommend-hyperparams">client.autoscientist.<a href="./src/adaption/resources/autoscientist.py">recommend_hyperparams</a>(\*\*<a href="src/adaption/types/autoscientist_recommend_hyperparams_params.py">params</a>) -> <a href="./src/adaption/types/autoscientist_recommend_hyperparams_response.py">AutoscientistRecommendHyperparamsResponse</a></code>

# TrainingModels

Types:

```python
from adaption.types import TrainingModelListResponse
```

Methods:

- <code title="get /api/v1/training-models">client.training_models.<a href="./src/adaption/resources/training_models.py">list</a>() -> <a href="./src/adaption/types/training_model_list_response.py">TrainingModelListResponse</a></code>

# Responses

Types:

```python
from adaption.types import (
    Response,
    ResponseError,
    ResponseIncompleteDetails,
    ResponseOutputContent,
    ResponseOutputItem,
    ResponseStreamEvent,
    ResponseUsage,
    ResponseDeleteResponse,
)
```

Methods:

- <code title="post /api/v1/responses">client.responses.<a href="./src/adaption/resources/responses/responses.py">create</a>(\*\*<a href="src/adaption/types/response_create_params.py">params</a>) -> <a href="./src/adaption/types/response.py">Response</a></code>
- <code title="get /api/v1/responses/{response_id}">client.responses.<a href="./src/adaption/resources/responses/responses.py">retrieve</a>(response_id) -> <a href="./src/adaption/types/response.py">Response</a></code>
- <code title="delete /api/v1/responses/{response_id}">client.responses.<a href="./src/adaption/resources/responses/responses.py">delete</a>(response_id) -> <a href="./src/adaption/types/response_delete_response.py">ResponseDeleteResponse</a></code>

## InputItems

Types:

```python
from adaption.types.responses import InputItemListResponse
```

Methods:

- <code title="get /api/v1/responses/{response_id}/input_items">client.responses.input_items.<a href="./src/adaption/resources/responses/input_items.py">list</a>(response_id, \*\*<a href="src/adaption/types/responses/input_item_list_params.py">params</a>) -> <a href="./src/adaption/types/responses/input_item_list_response.py">SyncCursorAfter[InputItemListResponse]</a></code>

# Chat

## Completions

Types:

```python
from adaption.types.chat import (
    ChatCompletion,
    ChatCompletionChunk,
    ChatCompletionError,
    ChatCompletionMessage,
    ChatCompletionUsage,
)
```

Methods:

- <code title="post /api/v1/chat/completions">client.chat.completions.<a href="./src/adaption/resources/chat/completions.py">create</a>(\*\*<a href="src/adaption/types/chat/completion_create_params.py">params</a>) -> <a href="./src/adaption/types/chat/chat_completion.py">ChatCompletion</a></code>

# Tools

Types:

```python
from adaption.types import ToolListResponse
```

Methods:

- <code title="get /api/v1/tools">client.tools.<a href="./src/adaption/resources/tools.py">list</a>() -> <a href="./src/adaption/types/tool_list_response.py">ToolListResponse</a></code>

# Models

Types:

```python
from adaption.types import ModelListResponse
```

Methods:

- <code title="get /api/v1/models">client.models.<a href="./src/adaption/resources/models.py">list</a>(\*\*<a href="src/adaption/types/model_list_params.py">params</a>) -> <a href="./src/adaption/types/model_list_response.py">ModelListResponse</a></code>
