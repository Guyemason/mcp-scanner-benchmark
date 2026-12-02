/**
 * MCPサーバーのエラーハンドラー
 * @param error エラーオブジェクト
 */
export function handleServerError(error) {
    console.error('[MCP Error]', error);
}
/**
 * プロセス終了時のクリーンアップハンドラー
 * @param server MCPサーバーインスタンス
 */
export function handleProcessTermination(server) {
    process.on('SIGINT', async () => {
        await server.close();
        process.exit(0);
    });
}
