import { ErrorCode, McpError } from '@modelcontextprotocol/sdk/types.js';
import { handleListIssues, handleCreateIssue, handleUpdateIssue, handleAddComment, } from './index.js';
export async function handleToolRequest(request) {
    try {
        const args = request.params.arguments;
        if (!args?.repo) {
            throw new McpError(ErrorCode.InvalidParams, 'Repository name is required');
        }
        switch (request.params.name) {
            case 'list_issues':
                return await handleListIssues({
                    repo: args.repo,
                    state: args?.state,
                    labels: args?.labels,
                });
            case 'create_issue': {
                if (!args?.title) {
                    throw new McpError(ErrorCode.InvalidParams, 'Title is required');
                }
                return await handleCreateIssue({
                    repo: args.repo,
                    title: args.title,
                    emoji: args?.emoji,
                    body: args?.body,
                    labels: args?.labels,
                    assignees: args?.assignees,
                });
            }
            case 'update_issue': {
                if (!args?.issue_number) {
                    throw new McpError(ErrorCode.InvalidParams, 'Issue number is required');
                }
                return await handleUpdateIssue({
                    repo: args.repo,
                    issue_number: Number(args.issue_number),
                    title: args?.title,
                    emoji: args?.emoji,
                    body: args?.body,
                    state: args?.state,
                    labels: args?.labels,
                    assignees: args?.assignees,
                });
            }
            case 'add_comment': {
                if (!args?.issue_number || !args?.body) {
                    throw new McpError(ErrorCode.InvalidParams, 'Issue number and body are required');
                }
                return await handleAddComment({
                    repo: args.repo,
                    issue_number: args.issue_number,
                    body: args.body,
                });
            }
            default:
                throw new McpError(ErrorCode.MethodNotFound, `Unknown tool: ${request.params.name}`);
        }
    }
    catch (error) {
        if (error instanceof McpError)
            throw error;
        throw new McpError(ErrorCode.InternalError, `GitHub API error: ${error.message}`);
    }
}
