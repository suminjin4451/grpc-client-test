import grpc
import closed_date_pb2
import closed_date_pb2_grpc

def run():
    # 서버 주소 (Spring Boot gRPC 서버의 host:port)
    channel = grpc.insecure_channel("localhost:9090")
    stub = closed_date_pb2_grpc.ClosedDateServiceStub(channel)

    # 요청 생성
    request = closed_date_pb2.ListClosedDatesRequest(
        organizationId="99999997",
        startDate="2022-06-01",
        endDate="2022-06-10",
        userId="주언주언",
        departmentCode="01"
    )
    print("Requesting closed dates...")
    # RPC 호출
    metadata = [("authorization", "Bearer qalmighty")]
    response = stub.ListClosedDates(request, metadata = metadata)
    print("Received response:")
    # 응답 출력
    for closed_date in response.closedDates:
        print(f"[{closed_date.seqNo}] "
              f"user={closed_date.userId}, "
              f"dept={closed_date.departmentCode}, "
              f"date={closed_date.date}, "
              f"time={closed_date.startTime}-{closed_date.endTime}")

if __name__ == "__main__":
    run()
