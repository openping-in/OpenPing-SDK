# FlowWorkflowUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**graph** | [**FlowGraph**](FlowGraph.md) |  | [optional] 

## Example

```python
from openping.models.flow_workflow_update import FlowWorkflowUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of FlowWorkflowUpdate from a JSON string
flow_workflow_update_instance = FlowWorkflowUpdate.from_json(json)
# print the JSON string representation of the object
print(FlowWorkflowUpdate.to_json())

# convert the object into a dict
flow_workflow_update_dict = flow_workflow_update_instance.to_dict()
# create an instance of FlowWorkflowUpdate from a dict
flow_workflow_update_from_dict = FlowWorkflowUpdate.from_dict(flow_workflow_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


